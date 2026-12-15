class_name ParentalGate
extends CanvasLayer

## Unified Toybox Storybook Parental Gate & Grown-Ups Menu:
## - 3.0-second continuous press-and-hold on top-right wooden lock badge
##   OR two-finger simultaneous downward drag to open Grown-Ups Menu.
## - Zero accidental toddler taps; matches toddler-puzzle & storybook-coloring-studio.

signal menu_opened
signal menu_closed

const HOLD_DURATION_SEC: float = 3.0
const TWO_FINGER_DRAG_THRESHOLD: float = 220.0
const LOCK_RADIUS: float = 48.0

const COL_PAPER := Color("#FFF9F0")
const COL_LINEN := Color("#F3E6D3")
const COL_BIRCH := Color("#E8D4B7")
const COL_WOOD_BORDER := Color("#C9A97E")
const COL_WOOD_DARK := Color("#9C7A54")
const COL_INK := Color("#4A3728")
const COL_INK_SOFT := Color("#7A6250")
const COL_GOLD := Color("#F4B860")
const COL_CORAL := Color("#E86F5C")
const COL_TEAL := Color("#4FA3B8")
const COL_MINT := Color("#68C294")

var _is_holding_lock: bool = false
var _hold_touch_index: int = -1
var _hold_elapsed: float = 0.0
var _menu_open: bool = false
var _reset_armed: bool = false

var _two_finger_starts: Dictionary = {}
var _two_finger_current: Dictionary = {}

var _lock_badge: Control = null
var _modal_backdrop: ColorRect = null
var _privacy_overlay: ColorRect = null

var _btn_order: Button = null
var _btn_play_mode: Button = null
var _btn_voice_style: Button = null
var _btn_letter_case: Button = null
var _btn_auto_advance: Button = null
var _btn_word_labels: Button = null
var _btn_jump_bar: Button = null
var _btn_sfx: Button = null
var _btn_music: Button = null
var _btn_haptics: Button = null
var _btn_reset: Button = null


class LockBadgeControl extends Control:
	var gate_ref: ParentalGate = null

	func _draw() -> void:
		if gate_ref == null:
			return
		var center: Vector2 = gate_ref.get_lock_center()
		var r: float = LOCK_RADIUS
		draw_circle(center + Vector2(0, 4), r, Color(0.24, 0.17, 0.11, 0.22))
		draw_circle(center, r, Color(1.0, 0.976, 0.941, 0.90))
		draw_arc(center, r, 0.0, TAU, 36, COL_WOOD_BORDER, 4.5, true)

		# Padlock shackle & body
		draw_arc(center + Vector2(0, -7), 12.0, PI, TAU, 20, COL_INK, 4.8, true)
		draw_rect(Rect2(center.x - 16, center.y - 5, 32, 25), COL_INK)
		draw_circle(center + Vector2(0, 6), 4.0, COL_PAPER)

		var prog: float = clampf(gate_ref._hold_elapsed / HOLD_DURATION_SEC, 0.0, 1.0)
		if prog > 0.01:
			draw_arc(center, r + 8.0, 0.0, TAU, 48, Color("#DFC7A7"), 7.0, true)
			draw_arc(center, r + 8.0, -PI * 0.5, -PI * 0.5 + TAU * prog, 48, COL_GOLD, 8.5, true)


func _ready() -> void:
	layer = 50
	_build_lock_overlay()
	_build_parent_modal()
	_build_privacy_modal()


func is_menu_open() -> bool:
	return _menu_open


func get_lock_center() -> Vector2:
	var vp := get_viewport().get_visible_rect().size
	if vp.x < 100.0:
		return Vector2(1840.0, 74.0)
	return Vector2(vp.x - 80.0, 76.0)


func is_point_on_lock_button(pos: Vector2) -> bool:
	return pos.distance_to(get_lock_center()) <= LOCK_RADIUS * 1.30


func _process(delta: float) -> void:
	if _is_holding_lock and not _menu_open:
		_hold_elapsed += delta
		if _lock_badge != null:
			_lock_badge.queue_redraw()
		if _hold_elapsed >= HOLD_DURATION_SEC:
			_is_holding_lock = false
			_hold_touch_index = -1
			_hold_elapsed = 0.0
			open_parent_menu()
	elif _hold_elapsed > 0.0:
		_hold_elapsed = maxf(0.0, _hold_elapsed - delta * 3.5)
		if _lock_badge != null:
			_lock_badge.queue_redraw()


func _input(event: InputEvent) -> void:
	if _menu_open:
		return

	if event is InputEventScreenTouch:
		var st := event as InputEventScreenTouch
		if st.pressed:
			if is_point_on_lock_button(st.position) and not _is_holding_lock:
				_is_holding_lock = true
				_hold_touch_index = st.index
				_hold_elapsed = 0.0
				get_viewport().set_input_as_handled()
			else:
				_two_finger_starts[st.index] = st.position
				_two_finger_current[st.index] = st.position
		else:
			if st.index == _hold_touch_index:
				_is_holding_lock = false
				_hold_touch_index = -1
			_two_finger_starts.erase(st.index)
			_two_finger_current.erase(st.index)

	elif event is InputEventScreenDrag:
		var sd := event as InputEventScreenDrag
		if sd.index == _hold_touch_index:
			if not is_point_on_lock_button(sd.position):
				_is_holding_lock = false
				_hold_touch_index = -1
			else:
				get_viewport().set_input_as_handled()
		elif _two_finger_starts.has(sd.index):
			_two_finger_current[sd.index] = sd.position
			_check_two_finger_drag_unlock()

	elif event is InputEventMouseButton and not DisplayServer.is_touchscreen_available():
		var mb := event as InputEventMouseButton
		if mb.button_index == MOUSE_BUTTON_LEFT:
			if mb.pressed and is_point_on_lock_button(mb.position):
				_is_holding_lock = true
				_hold_touch_index = -99
				_hold_elapsed = 0.0
				get_viewport().set_input_as_handled()
			elif not mb.pressed and _hold_touch_index == -99:
				_is_holding_lock = false
				_hold_touch_index = -1


func _check_two_finger_drag_unlock() -> void:
	if _two_finger_starts.size() != 2:
		return
	var keys: Array = _two_finger_starts.keys()
	var s0: Vector2 = _two_finger_starts[keys[0]]
	var s1: Vector2 = _two_finger_starts[keys[1]]
	var c0: Vector2 = _two_finger_current[keys[0]]
	var c1: Vector2 = _two_finger_current[keys[1]]
	if s0.y < 460.0 and s1.y < 460.0:
		if (c0.y - s0.y) >= TWO_FINGER_DRAG_THRESHOLD and (c1.y - s1.y) >= TWO_FINGER_DRAG_THRESHOLD:
			_two_finger_starts.clear()
			_two_finger_current.clear()
			open_parent_menu()


func open_parent_menu() -> void:
	_menu_open = true
	_disarm_reset()
	_sync_all_controls()
	_modal_backdrop.visible = true
	AppSettings.trigger_haptic(20)
	menu_opened.emit()


func close_parent_menu() -> void:
	_menu_open = false
	_disarm_reset()
	_modal_backdrop.visible = false
	_privacy_overlay.visible = false
	menu_closed.emit()


func _build_lock_overlay() -> void:
	var badge := LockBadgeControl.new()
	badge.gate_ref = self
	badge.set_anchors_preset(Control.PRESET_FULL_RECT)
	badge.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(badge)
	_lock_badge = badge


func _make_style(bg: Color, border: Color, radius: int = 28, bw: int = 5) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = bg
	sb.border_color = border
	sb.set_border_width_all(bw)
	sb.set_corner_radius_all(radius)
	sb.shadow_color = Color(0.24, 0.17, 0.11, 0.24)
	sb.shadow_size = 12
	sb.shadow_offset = Vector2(0, 4)
	return sb


func _style_btn(btn: Button, bg: Color, text_col: Color = Color.WHITE) -> void:
	var border := bg.darkened(0.28)
	var normal := _make_style(bg, border, 20, 4)
	normal.border_width_bottom = 7
	normal.shadow_size = 5
	var hover := _make_style(bg.lightened(0.06), border, 20, 4)
	hover.border_width_bottom = 7
	hover.shadow_size = 5
	var pressed := _make_style(bg.darkened(0.08), border, 20, 4)
	pressed.border_width_bottom = 4
	pressed.shadow_size = 2
	btn.focus_mode = Control.FOCUS_NONE
	btn.add_theme_stylebox_override("normal", normal)
	btn.add_theme_stylebox_override("hover", hover)
	btn.add_theme_stylebox_override("pressed", pressed)
	btn.add_theme_stylebox_override("focus", normal)
	btn.add_theme_color_override("font_color", text_col)
	btn.add_theme_color_override("font_hover_color", text_col)
	btn.add_theme_color_override("font_pressed_color", text_col)


func _make_row(label_text: String, btn_width: float = 250.0) -> Dictionary:
	var panel := PanelContainer.new()
	var sb := _make_style(Color("#F3E6D3"), Color("#DFC7A7"), 18, 2)
	sb.shadow_size = 0
	panel.add_theme_stylebox_override("panel", sb)

	var margin := MarginContainer.new()
	margin.add_theme_constant_override("margin_left", 22)
	margin.add_theme_constant_override("margin_right", 18)
	margin.add_theme_constant_override("margin_top", 10)
	margin.add_theme_constant_override("margin_bottom", 10)
	panel.add_child(margin)

	var hbox := HBoxContainer.new()
	hbox.add_theme_constant_override("separation", 14)
	margin.add_child(hbox)

	var lbl := Label.new()
	lbl.text = label_text
	lbl.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	lbl.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	lbl.add_theme_font_size_override("font_size", 25)
	lbl.add_theme_color_override("font_color", COL_INK)
	hbox.add_child(lbl)

	var btn := Button.new()
	btn.custom_minimum_size = Vector2(btn_width, 52)
	btn.add_theme_font_size_override("font_size", 22)
	hbox.add_child(btn)

	return {"row": panel, "button": btn}


func _build_parent_modal() -> void:
	_modal_backdrop = ColorRect.new()
	_modal_backdrop.color = Color(0.18, 0.13, 0.09, 0.62)
	_modal_backdrop.set_anchors_preset(Control.PRESET_FULL_RECT)
	_modal_backdrop.mouse_filter = Control.MOUSE_FILTER_STOP
	_modal_backdrop.visible = false
	add_child(_modal_backdrop)

	var center := CenterContainer.new()
	center.set_anchors_preset(Control.PRESET_FULL_RECT)
	_modal_backdrop.add_child(center)

	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(1060, 860)
	panel.add_theme_stylebox_override("panel", _make_style(COL_PAPER, COL_WOOD_BORDER, 32, 6))
	center.add_child(panel)

	var margin := MarginContainer.new()
	margin.add_theme_constant_override("margin_left", 36)
	margin.add_theme_constant_override("margin_right", 36)
	margin.add_theme_constant_override("margin_top", 26)
	margin.add_theme_constant_override("margin_bottom", 22)
	panel.add_child(margin)

	var root_vbox := VBoxContainer.new()
	root_vbox.add_theme_constant_override("separation", 14)
	margin.add_child(root_vbox)

	# Header
	var header := HBoxContainer.new()
	root_vbox.add_child(header)

	var title := Label.new()
	title.text = "Grown-Ups Menu"
	title.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	title.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	title.add_theme_font_size_override("font_size", 38)
	title.add_theme_color_override("font_color", COL_INK)
	header.add_child(title)

	var done_btn := Button.new()
	done_btn.text = "Done"
	done_btn.custom_minimum_size = Vector2(156, 64)
	done_btn.add_theme_font_size_override("font_size", 25)
	_style_btn(done_btn, Color("#348C64"))
	done_btn.pressed.connect(close_parent_menu)
	header.add_child(done_btn)

	root_vbox.add_child(HSeparator.new())

	# Two-column grid of crisp settings so everything fits cleanly with zero hunting!
	var grid := GridContainer.new()
	grid.columns = 2
	grid.size_flags_vertical = Control.SIZE_EXPAND_FILL
	grid.add_theme_constant_override("h_separation", 18)
	grid.add_theme_constant_override("v_separation", 12)
	root_vbox.add_child(grid)

	var r_order := _make_row("Letter Order", 210)
	_btn_order = r_order["button"]
	_btn_order.pressed.connect(func() -> void:
		AppSettings.set_shuffled_order(not AppSettings.shuffled_order)
		_sync_all_controls()
	)
	r_order["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_order["row"])

	var r_mode := _make_row("Play Mode", 210)
	_btn_play_mode = r_mode["button"]
	_btn_play_mode.pressed.connect(func() -> void:
		AppSettings.set_play_mode("find_it" if AppSettings.play_mode == "explore" else "explore")
		_sync_all_controls()
	)
	r_mode["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_mode["row"])

	var r_voice := _make_row("Voice Style", 210)
	_btn_voice_style = r_voice["button"]
	_btn_voice_style.pressed.connect(func() -> void:
		var next := "phonics" if AppSettings.voice_style == "classic" else ("simple" if AppSettings.voice_style == "phonics" else "classic")
		AppSettings.set_voice_style(next)
		_sync_all_controls()
	)
	r_voice["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_voice["row"])

	var r_case := _make_row("Letter Case", 210)
	_btn_letter_case = r_case["button"]
	_btn_letter_case.pressed.connect(func() -> void:
		var next := "upper" if AppSettings.letter_case == "both" else ("lower" if AppSettings.letter_case == "upper" else "both")
		AppSettings.set_letter_case(next)
		_sync_all_controls()
	)
	r_case["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_case["row"])

	var r_adv := _make_row("After All 3 Cards", 210)
	_btn_auto_advance = r_adv["button"]
	_btn_auto_advance.pressed.connect(func() -> void:
		AppSettings.set_auto_advance(not AppSettings.auto_advance)
		_sync_all_controls()
	)
	r_adv["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_adv["row"])

	var r_lbl := _make_row("Show Word Labels", 150)
	_btn_word_labels = r_lbl["button"]
	_btn_word_labels.pressed.connect(func() -> void:
		AppSettings.set_show_word_labels(not AppSettings.show_word_labels)
		_sync_all_controls()
	)
	r_lbl["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_lbl["row"])

	var r_jump := _make_row("A–Z Jump Bar", 150)
	_btn_jump_bar = r_jump["button"]
	_btn_jump_bar.pressed.connect(func() -> void:
		AppSettings.set_show_jump_bar(not AppSettings.show_jump_bar)
		_sync_all_controls()
	)
	r_jump["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_jump["row"])

	var r_sfx := _make_row("Sound & Voice", 150)
	_btn_sfx = r_sfx["button"]
	_btn_sfx.pressed.connect(func() -> void:
		AppSettings.set_sfx_muted(not AppSettings.sfx_muted)
		_sync_all_controls()
	)
	r_sfx["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_sfx["row"])

	var r_mus := _make_row("Background Music", 150)
	_btn_music = r_mus["button"]
	_btn_music.pressed.connect(func() -> void:
		AppSettings.set_music_muted(not AppSettings.music_muted)
		_sync_all_controls()
	)
	r_mus["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_mus["row"])

	var r_hap := _make_row("Gentle Haptics", 150)
	_btn_haptics = r_hap["button"]
	_btn_haptics.pressed.connect(func() -> void:
		AppSettings.set_haptics_enabled(not AppSettings.haptics_enabled)
		_sync_all_controls()
	)
	r_hap["row"].size_flags_horizontal = Control.SIZE_EXPAND_FILL
	grid.add_child(r_hap["row"])

	root_vbox.add_child(HSeparator.new())

	# Action row
	var actions := HBoxContainer.new()
	actions.add_theme_constant_override("separation", 18)
	root_vbox.add_child(actions)

	var privacy_btn := Button.new()
	privacy_btn.text = "Privacy Policy"
	privacy_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	privacy_btn.custom_minimum_size = Vector2(0, 68)
	privacy_btn.add_theme_font_size_override("font_size", 23)
	_style_btn(privacy_btn, Color("#308096"))
	privacy_btn.pressed.connect(func() -> void: _privacy_overlay.visible = true)
	actions.add_child(privacy_btn)

	_btn_reset = Button.new()
	_btn_reset.text = "Reset Stars"
	_btn_reset.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_btn_reset.custom_minimum_size = Vector2(0, 68)
	_btn_reset.add_theme_font_size_override("font_size", 23)
	_style_btn(_btn_reset, Color("#C47B2B"))
	_btn_reset.pressed.connect(_on_reset_pressed)
	actions.add_child(_btn_reset)

	var exit_btn := Button.new()
	exit_btn.text = "Exit App"
	exit_btn.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	exit_btn.custom_minimum_size = Vector2(0, 68)
	exit_btn.add_theme_font_size_override("font_size", 23)
	_style_btn(exit_btn, Color("#CC4838"))
	exit_btn.pressed.connect(func() -> void: get_tree().quit())
	actions.add_child(exit_btn)

	# Unified Toybox Storybook footer
	var footer := Label.new()
	footer.text = "Toybox Storybook • v0.1.0 Test Build"
	footer.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	footer.add_theme_font_size_override("font_size", 20)
	footer.add_theme_color_override("font_color", COL_INK_SOFT)
	root_vbox.add_child(footer)


func _build_privacy_modal() -> void:
	_privacy_overlay = ColorRect.new()
	_privacy_overlay.color = Color(0.18, 0.13, 0.09, 0.72)
	_privacy_overlay.set_anchors_preset(Control.PRESET_FULL_RECT)
	_privacy_overlay.mouse_filter = Control.MOUSE_FILTER_STOP
	_privacy_overlay.visible = false
	add_child(_privacy_overlay)

	var center := CenterContainer.new()
	center.set_anchors_preset(Control.PRESET_FULL_RECT)
	_privacy_overlay.add_child(center)

	var panel := PanelContainer.new()
	panel.custom_minimum_size = Vector2(820, 480)
	panel.add_theme_stylebox_override("panel", _make_style(COL_PAPER, COL_WOOD_BORDER, 32, 6))
	center.add_child(panel)

	var margin := MarginContainer.new()
	margin.add_theme_constant_override("margin_left", 40)
	margin.add_theme_constant_override("margin_right", 40)
	margin.add_theme_constant_override("margin_top", 32)
	margin.add_theme_constant_override("margin_bottom", 32)
	panel.add_child(margin)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 20)
	margin.add_child(vbox)

	var h := Label.new()
	h.text = "Privacy Policy (100% Offline)"
	h.add_theme_font_size_override("font_size", 34)
	h.add_theme_color_override("font_color", COL_INK)
	vbox.add_child(h)

	var body := Label.new()
	body.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	body.size_flags_vertical = Control.SIZE_EXPAND_FILL
	body.add_theme_font_size_override("font_size", 24)
	body.add_theme_color_override("font_color", COL_INK_SOFT)
	body.text = (
		"Alphabet Flashcards (Toybox Storybook Arcade) collects zero personal data, "
		+ "contains no ads, no analytics, no third-party SDKs, and requests no internet permission.\n\n"
		+ "All illustrations, sounds, and voiceovers are stored offline on your device. "
		+ "Parent preferences are saved locally in app storage only."
	)
	vbox.add_child(body)

	var ok_btn := Button.new()
	ok_btn.text = "Back to Menu"
	ok_btn.custom_minimum_size = Vector2(220, 64)
	ok_btn.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	ok_btn.add_theme_font_size_override("font_size", 24)
	_style_btn(ok_btn, Color("#348C64"))
	ok_btn.pressed.connect(func() -> void: _privacy_overlay.visible = false)
	vbox.add_child(ok_btn)


func _set_bool_pill(btn: Button, on: bool, on_text: String = "ON", off_text: String = "OFF") -> void:
	btn.text = on_text if on else off_text
	_style_btn(btn, Color("#348C64") if on else Color("#867A6E"))


func _sync_all_controls() -> void:
	if _btn_order == null:
		return
	_btn_order.text = "Shuffled" if AppSettings.shuffled_order else "A → Z"
	_style_btn(_btn_order, Color("#9B7EBD") if AppSettings.shuffled_order else Color("#4FA3B8"))

	_btn_play_mode.text = "Find It!" if AppSettings.play_mode == "find_it" else "Explore"
	_style_btn(_btn_play_mode, Color("#E86F5C") if AppSettings.play_mode == "find_it" else Color("#348C64"))

	match AppSettings.voice_style:
		"phonics":
			_btn_voice_style.text = "Phonics"
			_style_btn(_btn_voice_style, Color("#9B7EBD"))
		"simple":
			_btn_voice_style.text = "Simple Word"
			_style_btn(_btn_voice_style, Color("#C47B2B"))
		_:
			_btn_voice_style.text = "A is for..."
			_style_btn(_btn_voice_style, Color("#4FA3B8"))

	match AppSettings.letter_case:
		"upper":
			_btn_letter_case.text = "UPPER (A)"
		"lower":
			_btn_letter_case.text = "lower (a)"
		_:
			_btn_letter_case.text = "Both (Aa)"
	_style_btn(_btn_letter_case, Color("#4FA3B8"))

	_set_bool_pill(_btn_auto_advance, AppSettings.auto_advance, "Auto Next", "Tap Next")
	_set_bool_pill(_btn_word_labels, AppSettings.show_word_labels)
	_set_bool_pill(_btn_jump_bar, AppSettings.show_jump_bar)
	_set_bool_pill(_btn_sfx, not AppSettings.sfx_muted)
	_set_bool_pill(_btn_music, not AppSettings.music_muted)
	_set_bool_pill(_btn_haptics, AppSettings.haptics_enabled)


func _disarm_reset() -> void:
	_reset_armed = false
	if _btn_reset != null:
		_btn_reset.text = "Reset Stars"
		_style_btn(_btn_reset, Color("#C47B2B"))


func _on_reset_pressed() -> void:
	if not _reset_armed:
		_reset_armed = true
		_btn_reset.text = "Tap to Confirm"
		_style_btn(_btn_reset, Color("#B5382B"))
		AppSettings.trigger_haptic(14)
		return
	AppSettings.reset_progress()
	AppSettings.trigger_haptic(28)
	_reset_armed = false
	_btn_reset.text = "Stars Cleared!"
	_style_btn(_btn_reset, Color("#348C64"))
