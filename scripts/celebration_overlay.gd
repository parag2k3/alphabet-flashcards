class_name CelebrationOverlay
extends CanvasLayer

## Rotating Toybox Storybook letter-complete celebration overlay:
## Bubbles, Balloons, Falling Stars, and Confetti Party — lightweight 60 FPS,
## poppable on toddler tap, zero blocking!

enum ThemeKind {
	BUBBLES,
	BALLOONS,
	FALLING_STARS,
	CONFETTI,
}

const COLORS := [
	Color("#E86F5C"),
	Color("#4FA3B8"),
	Color("#F4B860"),
	Color("#68C294"),
	Color("#9B7EBD"),
]
const COL_INK := Color("#4A3728")

signal item_popped

var _theme_cursor: int = 0
var _items: Array[Dictionary] = []
var _canvas: Control = null


func _ready() -> void:
	layer = 30
	_canvas = Control.new()
	_canvas.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_canvas.set_anchors_preset(Control.PRESET_FULL_RECT)
	_canvas.draw.connect(_draw_items)
	add_child(_canvas)


func play_celebration(count: int = 18) -> void:
	var kind: ThemeKind = _theme_cursor as ThemeKind
	_theme_cursor = (_theme_cursor + 1) % 4
	var vp := get_viewport().get_visible_rect().size
	if vp.x < 100.0:
		vp = Vector2(1920.0, 1080.0)

	for i in range(count):
		var col: Color = COLORS[i % COLORS.size()]
		var from_bottom := (kind == ThemeKind.BUBBLES or kind == ThemeKind.BALLOONS)
		var x: float = randf_range(120.0, vp.x - 120.0)
		var y: float = (vp.y + randf_range(40.0, 260.0)) if from_bottom else randf_range(-240.0, -30.0)
		var vy: float = randf_range(-380.0, -230.0) if from_bottom else randf_range(210.0, 340.0)
		_items.append({
			"kind": kind,
			"pos": Vector2(x, y),
			"vel": Vector2(randf_range(-42.0, 42.0), vy),
			"radius": randf_range(34.0, 54.0) if kind != ThemeKind.CONFETTI else randf_range(14.0, 24.0),
			"color": col,
			"rot": randf_range(0.0, TAU),
			"rot_spd": randf_range(-2.6, 2.6),
			"wobble": randf_range(0.0, TAU),
			"life": 2.6,
		})
	_canvas.queue_redraw()


func clear_all() -> void:
	_items.clear()
	if _canvas != null:
		_canvas.queue_redraw()


func try_pop_at(screen_pos: Vector2) -> bool:
	for i in range(_items.size() - 1, -1, -1):
		var it: Dictionary = _items[i]
		var r: float = float(it["radius"]) * 1.45  # Generous poppable hitbox
		if (it["pos"] as Vector2).distance_to(screen_pos) <= r:
			_items.remove_at(i)
			item_popped.emit()
			_canvas.queue_redraw()
			return true
	return false


func _process(delta: float) -> void:
	if _items.is_empty():
		return
	for i in range(_items.size() - 1, -1, -1):
		var it: Dictionary = _items[i]
		it["wobble"] = float(it["wobble"]) + delta * 3.2
		var p: Vector2 = it["pos"]
		var v: Vector2 = it["vel"]
		p.x += (v.x + sin(float(it["wobble"])) * 38.0) * delta
		p.y += v.y * delta
		it["pos"] = p
		it["rot"] = float(it["rot"]) + float(it["rot_spd"]) * delta
		it["life"] = float(it["life"]) - delta
		if float(it["life"]) <= 0.0:
			_items.remove_at(i)
	_canvas.queue_redraw()


func _draw_items() -> void:
	if _canvas == null:
		return
	for it in _items:
		var pos: Vector2 = it["pos"]
		var r: float = float(it["radius"])
		var col: Color = it["color"]
		var alpha: float = clampf(float(it["life"]) / 0.55, 0.0, 1.0)
		col.a *= alpha
		var kind: ThemeKind = it["kind"]
		match kind:
			ThemeKind.BUBBLES:
				var fill := Color(col.r, col.g, col.b, 0.32 * alpha)
				_canvas.draw_circle(pos, r, fill)
				_canvas.draw_arc(pos, r, 0.0, TAU, 28, Color(col.r, col.g, col.b, 0.85 * alpha), 4.0, true)
				_canvas.draw_circle(pos + Vector2(-r * 0.34, -r * 0.32), r * 0.22, Color(1, 1, 1, 0.72 * alpha))
			ThemeKind.BALLOONS:
				_canvas.draw_line(pos + Vector2(0, r * 0.95), pos + Vector2(sin(float(it["wobble"])) * 10.0, r * 2.1), Color(COL_INK.r, COL_INK.g, COL_INK.b, 0.65 * alpha), 3.0, true)
				_canvas.draw_circle(pos, r, col)
				_canvas.draw_arc(pos, r, 0.0, TAU, 28, Color(COL_INK.r, COL_INK.g, COL_INK.b, 0.75 * alpha), 3.2, true)
				_canvas.draw_circle(pos + Vector2(-r * 0.32, -r * 0.32), r * 0.20, Color(1, 1, 1, 0.55 * alpha))
			ThemeKind.FALLING_STARS:
				var pts := PackedVector2Array()
				var rot: float = float(it["rot"])
				for k in range(10):
					var a: float = rot + float(k) * (PI / 5.0)
					var sr: float = r if (k % 2 == 0) else r * 0.46
					pts.append(pos + Vector2(cos(a) * sr, sin(a) * sr))
				_canvas.draw_colored_polygon(pts, col)
				var rim := PackedVector2Array(pts)
				rim.append(pts[0])
				_canvas.draw_polyline(rim, Color(COL_INK.r, COL_INK.g, COL_INK.b, 0.75 * alpha), 2.5, true)
			ThemeKind.CONFETTI:
				var rot: float = float(it["rot"])
				var ux := Vector2(cos(rot), sin(rot)) * r
				var uy := Vector2(-sin(rot), cos(rot)) * (r * 0.55)
				var quad := PackedVector2Array([pos - ux - uy, pos + ux - uy, pos + ux + uy, pos - ux + uy])
				_canvas.draw_colored_polygon(quad, col)
