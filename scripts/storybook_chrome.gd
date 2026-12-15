extends CanvasLayer

## Reusable Playful Toybox / Storybook frame & startup welcome stamp overlay.
## Draws a subtle 12px pastel wood/linen outer frame with corner stitching and
## a brief (~1.4s, non-blocking, auto-fading) wooden stamp welcome banner.

const COL_PAPER_CREAM: Color = Color("#FFF9F0")
const COL_PASTEL_LINEN: Color = Color("#F3E6D3")
const COL_WOOD_STITCH: Color = Color("#DFC7A7")
const COL_WOOD_BORDER: Color = Color("#C9A97E")
const COL_COCOA_INK: Color = Color("#4A3728")
const COL_BUTTERCUP_GOLD: Color = Color("#F4B860")

const FRAME_THICKNESS: float = 12.0
const BANNER_HOLD_SEC: float = 1.05
const BANNER_FADE_SEC: float = 0.35

@export var app_title: String = "Alphabet Flashcards"
@export var collection_label: String = "Toybox Storybook"

var _frame_control: Control = null
var _banner_container: Control = null


func _ready() -> void:
	layer = 40
	_build_storybook_frame()
	_build_welcome_stamp()


func _build_storybook_frame() -> void:
	_frame_control = Control.new()
	_frame_control.name = "StorybookFrame"
	_frame_control.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_frame_control.set_anchors_preset(Control.PRESET_FULL_RECT)
	_frame_control.draw.connect(_draw_storybook_frame)
	_frame_control.resized.connect(func() -> void: _frame_control.queue_redraw())
	add_child(_frame_control)


func _draw_storybook_frame() -> void:
	if _frame_control == null:
		return
	var sz: Vector2 = _frame_control.size
	if sz.x <= 40.0 or sz.y <= 40.0:
		return

	var t: float = FRAME_THICKNESS
	_frame_control.draw_rect(Rect2(0.0, 0.0, sz.x, t), COL_PASTEL_LINEN, true)
	_frame_control.draw_rect(Rect2(0.0, sz.y - t, sz.x, t), COL_PASTEL_LINEN, true)
	_frame_control.draw_rect(Rect2(0.0, t, t, sz.y - t * 2.0), COL_PASTEL_LINEN, true)
	_frame_control.draw_rect(Rect2(sz.x - t, t, t, sz.y - t * 2.0), COL_PASTEL_LINEN, true)

	var inner := Rect2(t, t, sz.x - t * 2.0, sz.y - t * 2.0)
	_frame_control.draw_rect(inner, COL_WOOD_BORDER, false, 3.0)

	var inset: float = t + 10.0
	var stitch_len: float = 16.0
	var stitch_gap: float = 10.0
	var corners: Array[Array] = [
		[Vector2(inset, inset), Vector2(1.0, 0.0), Vector2(0.0, 1.0)],
		[Vector2(sz.x - inset, inset), Vector2(-1.0, 0.0), Vector2(0.0, 1.0)],
		[Vector2(inset, sz.y - inset), Vector2(1.0, 0.0), Vector2(0.0, -1.0)],
		[Vector2(sz.x - inset, sz.y - inset), Vector2(-1.0, 0.0), Vector2(0.0, -1.0)],
	]
	for corner in corners:
		var origin: Vector2 = corner[0]
		var dir_x: Vector2 = corner[1]
		var dir_y: Vector2 = corner[2]
		for i in range(3):
			var offset: float = float(i) * (stitch_len + stitch_gap)
			_frame_control.draw_line(
				origin + dir_x * offset,
				origin + dir_x * (offset + stitch_len),
				COL_WOOD_STITCH,
				2.5,
				true
			)
			_frame_control.draw_line(
				origin + dir_y * offset,
				origin + dir_y * (offset + stitch_len),
				COL_WOOD_STITCH,
				2.5,
				true
			)


func _build_welcome_stamp() -> void:
	_banner_container = Control.new()
	_banner_container.name = "WelcomeStampOverlay"
	_banner_container.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_banner_container.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(_banner_container)

	var top_center := CenterContainer.new()
	top_center.mouse_filter = Control.MOUSE_FILTER_IGNORE
	top_center.anchor_left = 0.0
	top_center.anchor_right = 1.0
	top_center.anchor_top = 0.0
	top_center.anchor_bottom = 0.0
	top_center.offset_top = 34.0
	top_center.offset_bottom = 178.0
	_banner_container.add_child(top_center)

	var stamp := PanelContainer.new()
	stamp.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var style := StyleBoxFlat.new()
	style.bg_color = COL_PAPER_CREAM
	style.border_color = COL_WOOD_BORDER
	style.set_border_width_all(5)
	style.set_corner_radius_all(28)
	style.shadow_color = Color(0.29, 0.216, 0.157, 0.24)
	style.shadow_size = 14
	style.set_content_margin_all(20)
	style.content_margin_left = 34
	style.content_margin_right = 38
	stamp.add_theme_stylebox_override("panel", style)
	top_center.add_child(stamp)

	var row := HBoxContainer.new()
	row.mouse_filter = Control.MOUSE_FILTER_IGNORE
	row.add_theme_constant_override("separation", 20)
	stamp.add_child(row)

	var star_icon := Control.new()
	star_icon.mouse_filter = Control.MOUSE_FILTER_IGNORE
	star_icon.custom_minimum_size = Vector2(56.0, 56.0)
	star_icon.draw.connect(func() -> void: _draw_golden_star(star_icon, Vector2(28.0, 28.0), 22.0, 10.0))
	row.add_child(star_icon)

	var text_col := VBoxContainer.new()
	text_col.mouse_filter = Control.MOUSE_FILTER_IGNORE
	text_col.add_theme_constant_override("separation", 2)
	row.add_child(text_col)

	var kicker := Label.new()
	kicker.mouse_filter = Control.MOUSE_FILTER_IGNORE
	kicker.text = collection_label
	kicker.add_theme_font_size_override("font_size", 20)
	kicker.add_theme_color_override("font_color", COL_WOOD_BORDER.darkened(0.25))
	text_col.add_child(kicker)

	var heading := Label.new()
	heading.mouse_filter = Control.MOUSE_FILTER_IGNORE
	heading.text = app_title
	heading.add_theme_font_size_override("font_size", 32)
	heading.add_theme_color_override("font_color", COL_COCOA_INK)
	text_col.add_child(heading)

	var tween := create_tween()
	tween.tween_interval(BANNER_HOLD_SEC)
	tween.tween_property(_banner_container, "modulate:a", 0.0, BANNER_FADE_SEC).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	tween.tween_callback(func() -> void:
		if is_instance_valid(_banner_container):
			_banner_container.queue_free()
	)


func _draw_golden_star(canvas: Control, center: Vector2, outer_r: float, inner_r: float) -> void:
	var pts := PackedVector2Array()
	for i in range(10):
		var ang: float = -PI * 0.5 + float(i) * (PI / 5.0)
		var r: float = outer_r if (i % 2 == 0) else inner_r
		pts.append(center + Vector2(cos(ang), sin(ang)) * r)
	canvas.draw_colored_polygon(pts, COL_BUTTERCUP_GOLD)
	var outline := PackedVector2Array(pts)
	outline.append(pts[0])
	canvas.draw_polyline(outline, COL_COCOA_INK, 3.0, true)
