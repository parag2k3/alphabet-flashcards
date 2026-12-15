class_name FlashcardTile
extends Control

## Tactile Toybox Storybook wooden flashcard tile (ages 2-4):
## - Category-tinted rounded wooden rim + top-left category icon badge
## - Crisp 512x512 illustration inside a Node2D rig for smooth 60 FPS victory vignettes
## - Top-right Buttercup Gold star stamp when discovered
## - Optional word label with Coral-highlighted focus letter
## - Forgiving 1.25x hit region (> 480x560 px visual bounds)

const COL_PAPER := Color("#FFF9F0")
const COL_LINEN := Color("#F3E6D3")
const COL_WOOD_BORDER := Color("#C9A97E")
const COL_INK := Color("#4A3728")
const COL_GOLD := Color("#F4B860")
const COL_STAR_EMPTY := Color("#DFC7A7")

const CARD_SIZE := Vector2(490.0, 580.0)
const HITBOX_EXPANSION: float = 1.25  # +25% forgiving touch margin

var card_data: Dictionary = {}
var card_index: int = 0
var is_discovered: bool = false
var is_prompt_highlighted: bool = false

var _panel: Panel = null
var _accent_color: Color = Color("#E86F5C")
var _badge_tex: TextureRect = null
var _star_badge: Control = null
var _art_anchor: Control = null
var _art_rig: Node2D = null
var _art_sprite: Sprite2D = null
var _fx_layer: Node2D = null
var _word_label: RichTextLabel = null
var _hint_glow: Panel = null

var _victory_tween: Tween = null
var _hint_tween: Tween = null
var _star_tween: Tween = null


class StarBadgeControl extends Control:
	var filled: bool = false:
		set(v):
			filled = v
			queue_redraw()

	func _draw() -> void:
		var c: Vector2 = size * 0.5
		var outer_r: float = minf(size.x, size.y) * 0.44
		var inner_r: float = outer_r * 0.46
		var pts := PackedVector2Array()
		for i in range(10):
			var a: float = -PI * 0.5 + float(i) * (PI / 5.0)
			var r: float = outer_r if (i % 2 == 0) else inner_r
			pts.append(c + Vector2(cos(a) * r, sin(a) * r))
		if filled:
			draw_colored_polygon(pts, COL_GOLD)
			var rim := PackedVector2Array(pts)
			rim.append(pts[0])
			draw_polyline(rim, COL_INK, 3.2, true)
		else:
			draw_colored_polygon(pts, Color(0.95, 0.90, 0.83, 0.7))
			var rim := PackedVector2Array(pts)
			rim.append(pts[0])
			draw_polyline(rim, COL_STAR_EMPTY, 3.0, true)


func _ready() -> void:
	custom_minimum_size = CARD_SIZE
	size = CARD_SIZE
	pivot_offset = CARD_SIZE * 0.5
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_build_visuals()


func _build_visuals() -> void:
	# Soft Buttercup Gold idle-hint glow behind card
	_hint_glow = Panel.new()
	_hint_glow.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_hint_glow.position = Vector2(-14, -14)
	_hint_glow.size = CARD_SIZE + Vector2(28, 28)
	var glow_sb := StyleBoxFlat.new()
	glow_sb.bg_color = Color(0.957, 0.722, 0.376, 0.0)
	glow_sb.border_color = COL_GOLD
	glow_sb.set_border_width_all(10)
	glow_sb.set_corner_radius_all(46)
	_hint_glow.add_theme_stylebox_override("panel", glow_sb)
	_hint_glow.modulate.a = 0.0
	add_child(_hint_glow)

	# Main tactile paper-cream wooden flashcard panel
	_panel = Panel.new()
	_panel.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_panel.position = Vector2.ZERO
	_panel.size = CARD_SIZE
	add_child(_panel)
	_apply_panel_style(false)

	# Top-left category badge (Food / Animal-Plant / Thing)
	_badge_tex = TextureRect.new()
	_badge_tex.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_badge_tex.position = Vector2(24, 22)
	_badge_tex.size = Vector2(58, 58)
	_badge_tex.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	_badge_tex.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	add_child(_badge_tex)

	# Top-right golden star badge
	var star_ctrl := StarBadgeControl.new()
	star_ctrl.mouse_filter = Control.MOUSE_FILTER_IGNORE
	star_ctrl.position = Vector2(CARD_SIZE.x - 88, 18)
	star_ctrl.size = Vector2(68, 68)
	star_ctrl.pivot_offset = Vector2(34, 34)
	add_child(star_ctrl)
	_star_badge = star_ctrl

	# Centered Node2D illustration rig & victory FX layer
	_art_anchor = Control.new()
	_art_anchor.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_art_anchor.position = Vector2(CARD_SIZE.x * 0.5, 266.0)
	add_child(_art_anchor)

	_art_rig = Node2D.new()
	_art_anchor.add_child(_art_rig)

	_art_sprite = Sprite2D.new()
	_art_sprite.scale = Vector2(0.72, 0.72)  # 512 * 0.72 ~= 368px crisp illustration
	_art_rig.add_child(_art_sprite)

	_fx_layer = Node2D.new()
	_art_anchor.add_child(_fx_layer)

	# Word label at bottom (BBCode so focus letter highlights in Coral!)
	_word_label = RichTextLabel.new()
	_word_label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_word_label.bbcode_enabled = true
	_word_label.scroll_active = false
	_word_label.fit_content = false
	_word_label.position = Vector2(24, 466)
	_word_label.size = Vector2(CARD_SIZE.x - 48, 86)
	_word_label.add_theme_font_size_override("normal_font_size", 50)
	_word_label.add_theme_font_size_override("bold_font_size", 56)
	_word_label.add_theme_color_override("default_color", COL_INK)
	add_child(_word_label)


func _apply_panel_style(discovered: bool) -> void:
	if _panel == null:
		return
	var sb := StyleBoxFlat.new()
	sb.bg_color = COL_PAPER if not discovered else Color("#FFFDF7")
	sb.border_color = COL_GOLD if discovered else _accent_color
	sb.set_border_width_all(8 if discovered else 7)
	sb.border_width_bottom = 14
	sb.set_corner_radius_all(38)
	sb.shadow_color = Color(0.29, 0.216, 0.157, 0.24)
	sb.shadow_size = 12
	sb.shadow_offset = Vector2(0, 6)
	_panel.add_theme_stylebox_override("panel", sb)


func setup_card(data: Dictionary, idx: int) -> void:
	card_data = data
	card_index = idx
	is_discovered = false
	is_prompt_highlighted = false
	stop_idle_hint()

	if _victory_tween != null and _victory_tween.is_running():
		_victory_tween.kill()
	for child in _fx_layer.get_children():
		child.queue_free()
	_art_rig.position = Vector2.ZERO
	_art_rig.rotation = 0.0
	_art_rig.scale = Vector2.ONE

	var cat: String = str(data.get("category", "food"))
	_accent_color = AlphabetCatalog.CATEGORY_COLORS.get(cat, Color("#E86F5C"))
	_apply_panel_style(false)

	var badge_path: String = str(AlphabetCatalog.CATEGORY_BADGES.get(cat, ""))
	if not badge_path.is_empty() and ResourceLoader.exists(badge_path):
		_badge_tex.texture = load(badge_path) as Texture2D

	var art_path: String = str(data.get("art_path", ""))
	if not art_path.is_empty() and ResourceLoader.exists(art_path):
		_art_sprite.texture = load(art_path) as Texture2D
	else:
		_art_sprite.texture = null

	if _star_badge != null:
		(_star_badge as StarBadgeControl).filled = false
		_star_badge.scale = Vector2.ONE

	refresh_display_settings()


func refresh_display_settings() -> void:
	if card_data.is_empty() or _word_label == null:
		return
	var show_lbl: bool = true
	var case_mode: String = "both"
	var settings := get_node_or_null("/root/AppSettings")
	if settings != null:
		show_lbl = bool(settings.get("show_word_labels"))
		case_mode = str(settings.get("letter_case"))

	_word_label.visible = show_lbl
	_art_anchor.position.y = 266.0 if show_lbl else 296.0
	_art_sprite.scale = Vector2(0.72, 0.72) if show_lbl else Vector2(0.80, 0.80)

	var word: String = str(card_data.get("word", ""))
	var focus_idx: int = int(card_data.get("focus_char_index", 0))
	var font_sz: int = 40 if word.length() > 11 else 50
	_word_label.add_theme_font_size_override("normal_font_size", font_sz)
	_word_label.add_theme_font_size_override("bold_font_size", font_sz + 5)
	_word_label.text = AlphabetCatalog.format_word_bbcode(word, focus_idx, case_mode)


func get_forgiving_hit_rect() -> Rect2:
	var rect := get_global_rect()
	var extra_w: float = rect.size.x * (HITBOX_EXPANSION - 1.0) * 0.5
	var extra_h: float = rect.size.y * (HITBOX_EXPANSION - 1.0) * 0.5
	return rect.grow_individual(extra_w, extra_h, extra_w, extra_h)


func contains_point_forgiving(global_pos: Vector2) -> bool:
	return get_forgiving_hit_rect().has_point(global_pos)


func trigger_victory(mark_discovered: bool = true) -> void:
	stop_idle_hint()
	var newly_discovered: bool = mark_discovered and not is_discovered
	if mark_discovered:
		is_discovered = true
		_apply_panel_style(true)

	# Tactile card lift & settle
	var card_tw := create_tween()
	card_tw.tween_property(self, "scale", Vector2(1.06, 1.06), 0.14).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	card_tw.tween_property(self, "scale", Vector2.ONE, 0.24).set_trans(Tween.TRANS_ELASTIC)

	# Pop golden star stamp on first discovery
	if newly_discovered and _star_badge != null:
		(_star_badge as StarBadgeControl).filled = true
		if _star_tween != null and _star_tween.is_running():
			_star_tween.kill()
		_star_badge.scale = Vector2(0.15, 0.15)
		_star_tween = create_tween()
		_star_tween.tween_property(_star_badge, "scale", Vector2(1.25, 1.25), 0.20).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		_star_tween.tween_property(_star_badge, "scale", Vector2.ONE, 0.18).set_trans(Tween.TRANS_SINE)

	# Run bespoke card illustration victory vignette
	if _victory_tween != null and _victory_tween.is_running():
		_victory_tween.kill()
	var preset: String = str(card_data.get("anim_preset", "sparkle_spin"))
	_victory_tween = CardVictoryAnimator.play(self, _art_rig, _fx_layer, preset)


func play_gentle_nudge() -> void:
	# Soft friendly acknowledgement (used in Find It! mode on non-target tap — zero negative buzzers!)
	var tw := create_tween()
	tw.tween_property(self, "scale", Vector2(1.03, 1.03), 0.10)
	tw.tween_property(self, "scale", Vector2.ONE, 0.14)


func start_idle_hint() -> void:
	stop_idle_hint()
	_hint_tween = create_tween()
	_hint_tween.set_loops()
	_hint_tween.tween_property(_hint_glow, "modulate:a", 0.92, 0.45).set_trans(Tween.TRANS_SINE)
	_hint_tween.parallel().tween_property(self, "rotation_degrees", -3.0, 0.22).set_trans(Tween.TRANS_SINE)
	_hint_tween.tween_property(self, "rotation_degrees", 3.0, 0.26).set_trans(Tween.TRANS_SINE)
	_hint_tween.tween_property(self, "rotation_degrees", 0.0, 0.20).set_trans(Tween.TRANS_SINE)
	_hint_tween.parallel().tween_property(_hint_glow, "modulate:a", 0.18, 0.45).set_trans(Tween.TRANS_SINE)
	_hint_tween.tween_interval(0.9)


func stop_idle_hint() -> void:
	if _hint_tween != null and _hint_tween.is_running():
		_hint_tween.kill()
	rotation_degrees = 0.0
	if _hint_glow != null:
		_hint_glow.modulate.a = 0.0
