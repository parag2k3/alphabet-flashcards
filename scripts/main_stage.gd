extends Control

## Main Storybook Flashcard Stage for Toybox Storybook — Alphabet Flashcards.
## - Centered responsive 1920x1080 logical stage on 16:10 (2560x1600) & 16:9 devices
## - Tappable carved wooden Letter Block ('A a') + 3 chunky FlashcardTiles (Food, Animal/Plant, Thing)
## - High-quality en-US-AnaNeural voice queue with smooth BGM ducking + FluidSynth pentatonic SFX
## - Auto-advance celebration after all 3 cards discovered (or Tap Next if configured)
## - Optional A-Z Jump Bar, Find It! mode, 8s gentle idle hint, 48px palm rejection, 5-touch support

const STAGE_SIZE := Vector2(1920.0, 1080.0)
const IDLE_HINT_DELAY_SEC: float = 8.0

const COL_LINEN := Color("#F3E6D3")
const COL_PAPER := Color("#FFF9F0")
const COL_BIRCH := Color("#E8D4B7")
const COL_WOOD_BORDER := Color("#C9A97E")
const COL_WOOD_DARK := Color("#9C7A54")
const COL_INK := Color("#4A3728")
const COL_INK_SOFT := Color("#7A6250")
const COL_CORAL := Color("#E86F5C")
const COL_TEAL := Color("#4FA3B8")
const COL_GOLD := Color("#F4B860")
const COL_MINT := Color("#68C294")

var deck: DeckController = null
var _stage_root: Control = null
var _letter_block_panel: PanelContainer = null
var _letter_block_label: Label = null
var _find_prompt_banner: PanelContainer = null
var _find_prompt_label: Label = null
var _cards_row: Control = null
var _card_tiles: Array[FlashcardTile] = []
var _next_pill: Button = null
var _prev_pill: Button = null
var _progress_dots: HBoxContainer = null
var _jump_bar_panel: PanelContainer = null
var _jump_buttons: Array[Button] = []

var _celebration: CelebrationOverlay = null
var _parental_gate: ParentalGate = null

var _voice_player: AudioStreamPlayer = null
var _sfx_player: AudioStreamPlayer = null
var _voice_queue: Array[String] = []
var _audio_cache: Dictionary = {}

var _idle_elapsed: float = 0.0
var _hint_active: bool = false
var _transitioning: bool = false
var _letter_session_id: int = 0
var _celebration_counter: int = 0
var _next_pulse_tween: Tween = null


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE

	deck = DeckController.new(AppSettings.shuffled_order)

	_build_audio_players()
	_build_backdrop()
	_build_stage()

	_celebration = CelebrationOverlay.new()
	_celebration.item_popped.connect(_on_celebration_item_popped)
	add_child(_celebration)

	_parental_gate = ParentalGate.new()
	_parental_gate.menu_opened.connect(_on_parent_menu_opened)
	_parental_gate.menu_closed.connect(_on_parent_menu_closed)
	add_child(_parental_gate)

	AppSettings.settings_changed.connect(_on_settings_changed)
	get_viewport().size_changed.connect(_layout_stage)
	_layout_stage()

	_load_current_letter(false)


func _build_audio_players() -> void:
	_voice_player = AudioStreamPlayer.new()
	_voice_player.name = "VoicePlayer"
	_voice_player.bus = &"Voice"
	_voice_player.finished.connect(_on_voice_finished)
	add_child(_voice_player)

	_sfx_player = AudioStreamPlayer.new()
	_sfx_player.name = "SfxPlayer"
	_sfx_player.bus = &"SFX"
	add_child(_sfx_player)


func _build_backdrop() -> void:
	var bg := ColorRect.new()
	bg.name = "LinenBackdrop"
	bg.color = COL_LINEN
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	bg.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(bg)


func _build_stage() -> void:
	_stage_root = Control.new()
	_stage_root.name = "StageRoot"
	_stage_root.size = STAGE_SIZE
	_stage_root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(_stage_root)

	# 1. Big Carved Wooden Letter Block at Top Center (tappable!)
	_letter_block_panel = PanelContainer.new()
	_letter_block_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_letter_block_panel.position = Vector2(730, 44)
	_letter_block_panel.size = Vector2(460, 178)
	_letter_block_panel.pivot_offset = Vector2(230, 89)
	var block_sb := StyleBoxFlat.new()
	block_sb.bg_color = COL_BIRCH
	block_sb.border_color = COL_WOOD_DARK
	block_sb.set_border_width_all(7)
	block_sb.border_width_bottom = 14
	block_sb.set_corner_radius_all(36)
	block_sb.shadow_color = Color(0.24, 0.17, 0.11, 0.24)
	block_sb.shadow_size = 12
	block_sb.shadow_offset = Vector2(0, 5)
	_letter_block_panel.add_theme_stylebox_override("panel", block_sb)
	_stage_root.add_child(_letter_block_panel)

	var inner_pad := MarginContainer.new()
	inner_pad.mouse_filter = Control.MOUSE_FILTER_IGNORE
	inner_pad.add_theme_constant_override("margin_left", 18)
	inner_pad.add_theme_constant_override("margin_right", 18)
	inner_pad.add_theme_constant_override("margin_top", 12)
	inner_pad.add_theme_constant_override("margin_bottom", 12)
	_letter_block_panel.add_child(inner_pad)

	var inner_cream := PanelContainer.new()
	inner_cream.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var cream_sb := StyleBoxFlat.new()
	cream_sb.bg_color = COL_PAPER
	cream_sb.border_color = COL_WOOD_BORDER
	cream_sb.set_border_width_all(4)
	cream_sb.set_corner_radius_all(24)
	inner_cream.add_theme_stylebox_override("panel", cream_sb)
	inner_pad.add_child(inner_cream)

	_letter_block_label = Label.new()
	_letter_block_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_letter_block_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_letter_block_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_letter_block_label.add_theme_font_size_override("font_size", 104)
	_letter_block_label.add_theme_color_override("font_color", COL_INK)
	inner_cream.add_child(_letter_block_label)

	# Optional Find It! prompt banner perched cleanly under the letter block
	_find_prompt_banner = PanelContainer.new()
	_find_prompt_banner.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_find_prompt_banner.position = Vector2(610, 232)
	_find_prompt_banner.size = Vector2(700, 62)
	var fp_sb := StyleBoxFlat.new()
	fp_sb.bg_color = Color("#FBE4D5")
	fp_sb.border_color = COL_CORAL
	fp_sb.set_border_width_all(4)
	fp_sb.set_corner_radius_all(24)
	_find_prompt_banner.add_theme_stylebox_override("panel", fp_sb)
	_find_prompt_banner.visible = false
	_stage_root.add_child(_find_prompt_banner)

	_find_prompt_label = Label.new()
	_find_prompt_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_find_prompt_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_find_prompt_label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	_find_prompt_label.add_theme_font_size_override("font_size", 32)
	_find_prompt_label.add_theme_color_override("font_color", COL_INK)
	_find_prompt_banner.add_child(_find_prompt_label)

	# 2. Three Chunky Tactile Flashcards centered across the stage
	_cards_row = Control.new()
	_cards_row.name = "CardsRow"
	_cards_row.position = Vector2(0, 304)
	_cards_row.size = Vector2(STAGE_SIZE.x, 600)
	_cards_row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_stage_root.add_child(_cards_row)

	var card_xs: Array[float] = [145.0, 715.0, 1285.0]
	for i in range(3):
		var tile := FlashcardTile.new()
		tile.position = Vector2(card_xs[i], 0.0)
		_cards_row.add_child(tile)
		_card_tiles.append(tile)

	# 3. Bottom progress stars + optional Next / Prev wooden pills
	_progress_dots = HBoxContainer.new()
	_progress_dots.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_progress_dots.position = Vector2(760, 916)
	_progress_dots.size = Vector2(400, 56)
	_progress_dots.alignment = BoxContainer.ALIGNMENT_CENTER
	_progress_dots.add_theme_constant_override("separation", 24)
	_stage_root.add_child(_progress_dots)

	_prev_pill = _make_nav_button("‹", Vector2(150, 906), COL_WOOD_BORDER, COL_INK)
	_prev_pill.pressed.connect(func() -> void: _go_prev_letter())
	_stage_root.add_child(_prev_pill)

	_next_pill = _make_nav_button("Next ›", Vector2(1530, 906), COL_MINT, Color.WHITE)
	_next_pill.custom_minimum_size = Vector2(240, 86)
	_next_pill.size = Vector2(240, 86)
	_next_pill.pivot_offset = Vector2(120, 43)
	_next_pill.pressed.connect(func() -> void: _go_next_letter())
	_stage_root.add_child(_next_pill)

	# 4. Optional A-Z Wooden Jump Ribbon (toggled in Grown-Ups Menu)
	_build_jump_bar()
	_sync_chrome_visibility()


func _make_nav_button(label_txt: String, pos: Vector2, bg: Color, text_col: Color) -> Button:
	var btn := Button.new()
	btn.text = label_txt
	btn.position = pos
	btn.custom_minimum_size = Vector2(132, 86)
	btn.size = Vector2(132, 86)
	btn.focus_mode = Control.FOCUS_NONE
	btn.add_theme_font_size_override("font_size", 38)
	var border := bg.darkened(0.28)
	var normal := StyleBoxFlat.new()
	normal.bg_color = bg
	normal.border_color = border
	normal.set_border_width_all(4)
	normal.border_width_bottom = 8
	normal.set_corner_radius_all(28)
	normal.shadow_color = Color(0.24, 0.17, 0.11, 0.22)
	normal.shadow_size = 8
	var pressed := normal.duplicate() as StyleBoxFlat
	pressed.bg_color = bg.darkened(0.08)
	pressed.border_width_bottom = 4
	btn.add_theme_stylebox_override("normal", normal)
	btn.add_theme_stylebox_override("hover", normal)
	btn.add_theme_stylebox_override("pressed", pressed)
	btn.add_theme_stylebox_override("focus", normal)
	btn.add_theme_color_override("font_color", text_col)
	btn.add_theme_color_override("font_hover_color", text_col)
	btn.add_theme_color_override("font_pressed_color", text_col)
	return btn


func _build_jump_bar() -> void:
	_jump_bar_panel = PanelContainer.new()
	_jump_bar_panel.position = Vector2(84, 922)
	_jump_bar_panel.size = Vector2(1752, 118)
	var sb := StyleBoxFlat.new()
	sb.bg_color = Color("#FFF9F0")
	sb.border_color = COL_WOOD_BORDER
	sb.set_border_width_all(4)
	sb.set_corner_radius_all(28)
	sb.shadow_color = Color(0.24, 0.17, 0.11, 0.18)
	sb.shadow_size = 8
	_jump_bar_panel.add_theme_stylebox_override("panel", sb)
	_stage_root.add_child(_jump_bar_panel)

	var margin := MarginContainer.new()
	margin.add_theme_constant_override("margin_left", 16)
	margin.add_theme_constant_override("margin_right", 16)
	margin.add_theme_constant_override("margin_top", 12)
	margin.add_theme_constant_override("margin_bottom", 12)
	_jump_bar_panel.add_child(margin)

	var scroll := ScrollContainer.new()
	scroll.vertical_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_AUTO
	margin.add_child(scroll)

	var hbox := HBoxContainer.new()
	hbox.add_theme_constant_override("separation", 10)
	scroll.add_child(hbox)

	var all_letters := AlphabetCatalog.get_all_letters()
	_jump_buttons.clear()
	for idx in range(all_letters.size()):
		var letter_str: String = str(all_letters[idx]["letter"])
		var b := Button.new()
		b.text = letter_str
		b.custom_minimum_size = Vector2(82, 82)
		b.focus_mode = Control.FOCUS_NONE
		b.add_theme_font_size_override("font_size", 34)
		var captured_idx: int = idx
		b.pressed.connect(func() -> void: _jump_to_letter(captured_idx))
		hbox.add_child(b)
		_jump_buttons.append(b)


func _refresh_jump_bar_styles() -> void:
	if _jump_buttons.is_empty():
		return
	var cur_idx := deck.get_current_letter_index()
	var all_letters := AlphabetCatalog.get_all_letters()
	for i in range(_jump_buttons.size()):
		var b := _jump_buttons[i]
		var letter_str: String = str(all_letters[i]["letter"])
		var is_cur := (i == cur_idx)
		var is_done := AppSettings.is_letter_completed(letter_str)
		b.text = letter_str.to_lower() if AppSettings.letter_case == "lower" else letter_str
		var bg := COL_CORAL if is_cur else (COL_GOLD if is_done else COL_BIRCH)
		var fg := Color.WHITE if is_cur else COL_INK
		var sb := StyleBoxFlat.new()
		sb.bg_color = bg
		sb.border_color = bg.darkened(0.28)
		sb.set_border_width_all(3)
		sb.border_width_bottom = 6
		sb.set_corner_radius_all(18)
		b.add_theme_stylebox_override("normal", sb)
		b.add_theme_stylebox_override("hover", sb)
		b.add_theme_stylebox_override("pressed", sb)
		b.add_theme_color_override("font_color", fg)
		b.add_theme_color_override("font_hover_color", fg)
		b.add_theme_color_override("font_pressed_color", fg)


func _layout_stage() -> void:
	var vp := get_viewport().get_visible_rect().size
	if vp.x < 100.0 or vp.y < 100.0 or _stage_root == null:
		return
	var scale_f := minf(vp.x / STAGE_SIZE.x, vp.y / STAGE_SIZE.y)
	_stage_root.scale = Vector2(scale_f, scale_f)
	_stage_root.position = (vp - STAGE_SIZE * scale_f) * 0.5


func _sync_chrome_visibility() -> void:
	var show_jump := AppSettings.show_jump_bar
	_jump_bar_panel.visible = show_jump
	_cards_row.position.y = 282.0 if show_jump else 304.0
	_prev_pill.visible = (not show_jump) and (not AppSettings.auto_advance)
	_next_pill.visible = (not show_jump) and (not AppSettings.auto_advance or deck.is_letter_complete())
	_progress_dots.visible = not show_jump
	_find_prompt_banner.visible = AppSettings.play_mode == "find_it"
	if show_jump:
		_refresh_jump_bar_styles()


func _load_current_letter(animate_entry: bool) -> void:
	_letter_session_id += 1
	_transitioning = false
	_idle_elapsed = 0.0
	_hint_active = false
	_stop_next_pulse()
	_clear_voice_queue()

	deck.reset_current_letter_progress()
	var letter_data := deck.get_current_letter_data()
	var letter_str: String = str(letter_data["letter"])
	_letter_block_label.text = AlphabetCatalog.format_letter_display(letter_str, AppSettings.letter_case)

	var cards: Array = letter_data["cards"]
	for i in range(3):
		_card_tiles[i].setup_card(cards[i], i)

	_update_progress_stars()
	_sync_chrome_visibility()
	_update_find_it_prompt()

	if animate_entry:
		_play_sfx("res://assets/audio/sfx/page_turn.ogg")
		_cards_row.modulate.a = 0.0
		_cards_row.position.x = 64.0
		var tw := create_tween()
		tw.set_parallel(true)
		tw.tween_property(_cards_row, "modulate:a", 1.0, 0.28).set_trans(Tween.TRANS_SINE)
		tw.tween_property(_cards_row, "position:x", 0.0, 0.30).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)

	_bounce_letter_block()

	# Announce the new letter (and Find It! prompt if enabled)
	if AppSettings.voice_style == "phonics":
		_enqueue_voice(str(letter_data["voice_phonics"]))
	else:
		_enqueue_voice(str(letter_data["voice_letter"]))

	if AppSettings.play_mode == "find_it" and deck.find_it_target_index >= 0:
		var target_card: Dictionary = cards[deck.find_it_target_index]
		_enqueue_voice(str(target_card["voice_find"]))


func _update_find_it_prompt() -> void:
	if AppSettings.play_mode != "find_it":
		_find_prompt_banner.visible = false
		return
	_find_prompt_banner.visible = true
	if deck.find_it_target_index < 0:
		_find_prompt_label.text = "You found all three!"
		return
	var cards: Array = deck.get_current_letter_data()["cards"]
	var target_word: String = str(cards[deck.find_it_target_index]["word"])
	_find_prompt_label.text = "Can you find the %s?" % target_word


func _update_progress_stars() -> void:
	for child in _progress_dots.get_children():
		child.queue_free()
	var count := deck.get_discovered_count()
	for i in range(3):
		var dot := Label.new()
		dot.mouse_filter = Control.MOUSE_FILTER_IGNORE
		dot.text = "★" if i < count else "☆"
		dot.add_theme_font_size_override("font_size", 46)
		dot.add_theme_color_override("font_color", COL_GOLD if i < count else COL_WOOD_BORDER)
		_progress_dots.add_child(dot)


func _process(delta: float) -> void:
	if _parental_gate != null and _parental_gate.is_menu_open():
		return
	if _transitioning or deck.is_letter_complete():
		return
	_idle_elapsed += delta
	if not _hint_active and _idle_elapsed >= IDLE_HINT_DELAY_SEC:
		_hint_active = true
		var hint_idx := deck.find_it_target_index if AppSettings.play_mode == "find_it" else deck.get_first_undiscovered_card()
		if hint_idx >= 0 and hint_idx < _card_tiles.size():
			_card_tiles[hint_idx].start_idle_hint()


func _input(event: InputEvent) -> void:
	if _parental_gate != null and _parental_gate.is_menu_open():
		return

	if event is InputEventScreenTouch:
		var st := event as InputEventScreenTouch
		if st.pressed:
			if _parental_gate.is_point_on_lock_button(st.position):
				return
			var vp := get_viewport().get_visible_rect().size
			if not deck.register_touch_start(st.index, st.position, vp):
				return
			_handle_pointer_tap(st.position)
		else:
			deck.register_touch_end(st.index)

	elif event is InputEventMouseButton and not DisplayServer.is_touchscreen_available():
		var mb := event as InputEventMouseButton
		if mb.button_index == MOUSE_BUTTON_LEFT and mb.pressed:
			if _parental_gate.is_point_on_lock_button(mb.position):
				return
			var vp := get_viewport().get_visible_rect().size
			if deck.is_edge_palm_touch(mb.position, vp):
				return
			_handle_pointer_tap(mb.position)


func _handle_pointer_tap(screen_pos: Vector2) -> void:
	_idle_elapsed = 0.0
	if _hint_active:
		_hint_active = false
		for tile in _card_tiles:
			tile.stop_idle_hint()

	# Poppable celebration bubbles/balloons/stars
	if _celebration != null and _celebration.try_pop_at(screen_pos):
		return

	# Big carved wooden Letter Block tap!
	var block_rect := _letter_block_panel.get_global_rect().grow(24.0)
	if block_rect.has_point(screen_pos):
		_on_letter_block_tapped()
		return

	# Check all 3 cards with forgiving 1.25x hitboxes (pick closest center if overlapping)
	var best_idx: int = -1
	var best_dist: float = INF
	for i in range(_card_tiles.size()):
		var tile := _card_tiles[i]
		if tile.contains_point_forgiving(screen_pos):
			var center := tile.get_global_rect().get_center()
			var d := screen_pos.distance_to(center)
			if d < best_dist:
				best_dist = d
				best_idx = i
	if best_idx != -1:
		_on_card_tapped(best_idx)


func _on_letter_block_tapped() -> void:
	AppSettings.trigger_haptic(15)
	_bounce_letter_block()
	_play_sfx("res://assets/audio/sfx/letter_tap.ogg")
	_clear_voice_queue()
	var letter_data := deck.get_current_letter_data()
	if AppSettings.voice_style == "phonics":
		_enqueue_voice(str(letter_data["voice_phonics"]))
	else:
		_enqueue_voice(str(letter_data["voice_letter"]))


func _bounce_letter_block() -> void:
	var tw := create_tween()
	tw.tween_property(_letter_block_panel, "scale", Vector2(1.10, 0.92), 0.11).set_trans(Tween.TRANS_SINE)
	tw.tween_property(_letter_block_panel, "scale", Vector2(0.96, 1.06), 0.14).set_trans(Tween.TRANS_BACK)
	tw.tween_property(_letter_block_panel, "scale", Vector2.ONE, 0.16).set_trans(Tween.TRANS_ELASTIC)


func _on_card_tapped(card_idx: int) -> void:
	if _transitioning:
		return
	var tile := _card_tiles[card_idx]
	var letter_data := deck.get_current_letter_data()
	var card_data: Dictionary = tile.card_data
	AppSettings.trigger_haptic(20)

	# Optional "Find It!" mode: gentle positive feedback, zero negative buzzers!
	if AppSettings.play_mode == "find_it" and not deck.is_letter_complete():
		if card_idx != deck.find_it_target_index:
			tile.play_gentle_nudge()
			_play_sfx("res://assets/audio/sfx/card_replay.ogg")
			_clear_voice_queue()
			_enqueue_voice(str(card_data["voice_word"]))
			if deck.find_it_target_index >= 0:
				var target_card: Dictionary = letter_data["cards"][deck.find_it_target_index]
				_enqueue_voice(str(target_card["voice_find"]))
				_card_tiles[deck.find_it_target_index].start_idle_hint()
			return

	var was_new := deck.mark_card_discovered(card_idx)
	tile.trigger_victory(true)
	_update_progress_stars()

	# Ascending C Major Pentatonic marimba chime per discovery!
	if was_new:
		var n := clampi(deck.get_discovered_count(), 1, 3)
		_play_sfx("res://assets/audio/sfx/card_tap_%d.ogg" % n)
	else:
		_play_sfx("res://assets/audio/sfx/card_replay.ogg")

	_clear_voice_queue()
	match AppSettings.voice_style:
		"phonics":
			_enqueue_voice(str(letter_data["voice_phonics"]))
			_enqueue_voice(str(card_data["voice_card"]))
		"simple":
			_enqueue_voice(str(card_data["voice_word"]))
		_:
			_enqueue_voice(str(card_data["voice_card"]))

	if AppSettings.play_mode == "find_it" and not deck.is_letter_complete():
		_update_find_it_prompt()
		if deck.find_it_target_index >= 0:
			var next_target: Dictionary = letter_data["cards"][deck.find_it_target_index]
			_enqueue_voice(str(next_target["voice_find"]))

	# Did this tap complete all 3 cards for the current letter?
	if was_new and deck.is_letter_complete():
		_on_all_three_discovered(_letter_session_id)


func _on_all_three_discovered(session_id: int) -> void:
	var letter_str: String = str(deck.get_current_letter_data()["letter"])
	AppSettings.mark_letter_completed(letter_str)
	_update_find_it_prompt()
	if AppSettings.show_jump_bar:
		_refresh_jump_bar_styles()

	# Wait gracefully for the 3rd card's victory animation & voiceover to finish
	_transitioning = AppSettings.auto_advance
	await _wait_until_voice_quiet(session_id)
	if session_id != _letter_session_id:
		return

	await get_tree().create_timer(0.42).timeout
	if session_id != _letter_session_id:
		return

	# Joyful Letter Complete celebration!
	_play_sfx("res://assets/audio/sfx/letter_complete.ogg")
	_celebration.play_celebration(18)
	AppSettings.trigger_haptic(28)

	_celebration_counter += 1
	if _celebration_counter % 2 == 1:
		var praise_idx := ((_celebration_counter - 1) % 6) + 1
		_enqueue_voice("res://assets/audio/voice/celebrate_%d.ogg" % praise_idx)

	if AppSettings.auto_advance:
		await get_tree().create_timer(1.65).timeout
		if session_id != _letter_session_id:
			return
		_go_next_letter()
	else:
		_transitioning = false
		_sync_chrome_visibility()
		_start_next_pulse()


func _wait_until_voice_quiet(session_id: int) -> void:
	var waited: float = 0.0
	while waited < 4.5 and session_id == _letter_session_id:
		if not _voice_player.playing and _voice_queue.is_empty():
			return
		await get_tree().create_timer(0.08).timeout
		waited += 0.08


func _go_next_letter() -> void:
	deck.advance_next()
	_load_current_letter(true)


func _go_prev_letter() -> void:
	deck.advance_prev()
	_load_current_letter(true)


func _jump_to_letter(idx: int) -> void:
	AppSettings.trigger_haptic(14)
	deck.jump_to_letter_index(idx)
	_load_current_letter(true)


func _start_next_pulse() -> void:
	_stop_next_pulse()
	if not _next_pill.visible:
		return
	_next_pulse_tween = create_tween()
	_next_pulse_tween.set_loops()
	_next_pulse_tween.tween_property(_next_pill, "scale", Vector2(1.08, 1.08), 0.48).set_trans(Tween.TRANS_SINE)
	_next_pulse_tween.tween_property(_next_pill, "scale", Vector2.ONE, 0.48).set_trans(Tween.TRANS_SINE)


func _stop_next_pulse() -> void:
	if _next_pulse_tween != null and _next_pulse_tween.is_running():
		_next_pulse_tween.kill()
	if _next_pill != null:
		_next_pill.scale = Vector2.ONE


func _on_celebration_item_popped() -> void:
	AppSettings.trigger_haptic(12)
	_play_sfx("res://assets/audio/sfx/bubble_pop.ogg")


func _on_parent_menu_opened() -> void:
	_clear_voice_queue()
	for tile in _card_tiles:
		tile.stop_idle_hint()


func _on_parent_menu_closed() -> void:
	_idle_elapsed = 0.0


func _on_settings_changed(key: String) -> void:
	match key:
		"shuffled_order":
			deck.set_shuffled(AppSettings.shuffled_order)
		"letter_case":
			var letter_str: String = str(deck.get_current_letter_data()["letter"])
			_letter_block_label.text = AlphabetCatalog.format_letter_display(letter_str, AppSettings.letter_case)
			for tile in _card_tiles:
				tile.refresh_display_settings()
			_refresh_jump_bar_styles()
		"show_word_labels":
			for tile in _card_tiles:
				tile.refresh_display_settings()
		"show_jump_bar", "auto_advance":
			_sync_chrome_visibility()
		"play_mode":
			deck.pick_next_find_it_target()
			_sync_chrome_visibility()
			_update_find_it_prompt()
		"progress_reset":
			_refresh_jump_bar_styles()


# =============================================================================
# Studio Audio & Voice Queue with BGM Ducking
# =============================================================================

func _load_audio(path: String) -> AudioStream:
	if _audio_cache.has(path):
		return _audio_cache[path] as AudioStream
	if not ResourceLoader.exists(path):
		return null
	var stream := load(path) as AudioStream
	if stream is AudioStreamOggVorbis:
		(stream as AudioStreamOggVorbis).loop = false
	_audio_cache[path] = stream
	return stream


func _play_sfx(path: String) -> void:
	if DisplayServer.get_name() == "headless":
		return
	var stream := _load_audio(path)
	if stream == null:
		return
	_sfx_player.stream = stream
	_sfx_player.play()


func _clear_voice_queue() -> void:
	_voice_queue.clear()
	if _voice_player != null and _voice_player.playing:
		_voice_player.stop()
	AppSettings.duck_bgm(false)


func _enqueue_voice(path: String) -> void:
	if DisplayServer.get_name() == "headless":
		return
	if path.is_empty():
		return
	_voice_queue.append(path)
	if not _voice_player.playing:
		_play_next_voice()


func _play_next_voice() -> void:
	while not _voice_queue.is_empty():
		var next_path: String = _voice_queue.pop_front()
		var stream := _load_audio(next_path)
		if stream != null:
			AppSettings.duck_bgm(true)
			_voice_player.stream = stream
			_voice_player.play()
			return
	AppSettings.duck_bgm(false)


func _on_voice_finished() -> void:
	if not _voice_queue.is_empty():
		_play_next_voice()
	else:
		AppSettings.duck_bgm(false)
