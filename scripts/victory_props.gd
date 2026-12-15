class_name VictoryProps
extends RefCounted

## Lightweight procedural 2D CanvasItem props for 60 FPS card victory vignettes.
## Uses the exact Toybox Storybook palette + warm cocoa ink (#4A3728) outlines.

const COL_INK := Color("#4A3728")
const COL_GOLD := Color("#F4B860")
const COL_CORAL := Color("#E86F5C")
const COL_TEAL := Color("#4FA3B8")
const COL_MINT := Color("#68C294")
const COL_LAVENDER := Color("#9B7EBD")
const COL_CREAM := Color("#FFF9F0")


class SparkleStarProp extends Node2D:
	var outer_r: float = 20.0
	var fill_color: Color = COL_GOLD

	func _draw() -> void:
		var pts := PackedVector2Array()
		var inner_r: float = outer_r * 0.45
		for i in range(10):
			var a: float = -PI * 0.5 + float(i) * (PI / 5.0)
			var r: float = outer_r if (i % 2 == 0) else inner_r
			pts.append(Vector2(cos(a) * r, sin(a) * r))
		draw_colored_polygon(pts, fill_color)
		var rim := PackedVector2Array(pts)
		rim.append(pts[0])
		draw_polyline(rim, COL_INK, 2.5, true)


class HeartProp extends Node2D:
	var radius: float = 18.0
	var fill_color: Color = COL_CORAL

	func _draw() -> void:
		var pts := PackedVector2Array()
		for i in range(28):
			var t: float = float(i) / 28.0 * TAU
			var x: float = 16.0 * pow(sin(t), 3)
			var y: float = -(13.0 * cos(t) - 5.0 * cos(2.0 * t) - 2.0 * cos(3.0 * t) - cos(4.0 * t))
			pts.append(Vector2(x, y) * (radius / 16.0))
		draw_colored_polygon(pts, fill_color)
		var rim := PackedVector2Array(pts)
		rim.append(pts[0])
		draw_polyline(rim, COL_INK, 2.4, true)


class MusicNoteProp extends Node2D:
	var fill_color: Color = COL_TEAL

	func _draw() -> void:
		draw_circle(Vector2(-6, 10), 10.0, fill_color)
		draw_arc(Vector2(-6, 10), 10.0, 0.0, TAU, 18, COL_INK, 2.5, true)
		draw_line(Vector2(3, 10), Vector2(3, -18), COL_INK, 4.0, true)
		var flag := PackedVector2Array([Vector2(3, -18), Vector2(18, -11), Vector2(16, -2), Vector2(3, -8)])
		draw_colored_polygon(flag, fill_color)
		draw_polyline(flag, COL_INK, 2.2, true)


class WaterDropProp extends Node2D:
	var radius: float = 14.0
	var fill_color: Color = Color("#7CC4E8")

	func _draw() -> void:
		var pts := PackedVector2Array([
			Vector2(0, -radius * 1.45),
			Vector2(radius * 0.92, radius * 0.15),
			Vector2(radius * 0.6, radius * 0.95),
			Vector2(0, radius * 1.1),
			Vector2(-radius * 0.6, radius * 0.95),
			Vector2(-radius * 0.92, radius * 0.15),
		])
		draw_colored_polygon(pts, fill_color)
		var rim := PackedVector2Array(pts)
		rim.append(pts[0])
		draw_polyline(rim, COL_INK, 2.4, true)
		draw_circle(Vector2(-radius * 0.25, radius * 0.1), radius * 0.22, Color(1, 1, 1, 0.75))


class SteamPuffProp extends Node2D:
	var radius: float = 20.0
	var fill_color: Color = COL_CREAM

	func _draw() -> void:
		draw_circle(Vector2(-radius * 0.45, 2), radius * 0.65, fill_color)
		draw_circle(Vector2(radius * 0.45, 2), radius * 0.65, fill_color)
		draw_circle(Vector2(0, -radius * 0.25), radius * 0.80, fill_color)
		draw_arc(Vector2(0, -radius * 0.25), radius * 0.80, PI * 1.05, PI * 1.95, 16, Color(0.75, 0.65, 0.55, 0.55), 2.5, true)


class SprinkleProp extends Node2D:
	var length: float = 22.0
	var fill_color: Color = COL_CORAL

	func _draw() -> void:
		var r := Rect2(-length * 0.5, -5.0, length, 10.0)
		draw_rect(r, fill_color, true)
		draw_rect(r, COL_INK, false, 2.2)


class SnowflakeProp extends Node2D:
	var radius: float = 16.0
	var fill_color: Color = Color("#D8EEF8")

	func _draw() -> void:
		for i in range(6):
			var a: float = float(i) * (PI / 3.0)
			var p := Vector2(cos(a), sin(a)) * radius
			draw_line(Vector2.ZERO, p, fill_color, 4.0, true)
			draw_line(Vector2.ZERO, p, COL_TEAL, 2.0, true)
		draw_circle(Vector2.ZERO, 4.0, Color.WHITE)


class GlowHaloProp extends Node2D:
	var radius: float = 145.0
	var glow_color: Color = Color(1.0, 0.88, 0.45, 0.42)

	func _draw() -> void:
		draw_circle(Vector2.ZERO, radius, glow_color)
		draw_circle(Vector2.ZERO, radius * 0.68, Color(glow_color.r, glow_color.g, glow_color.b, glow_color.a * 1.25))
		for i in range(12):
			var a: float = float(i) * (TAU / 12.0)
			draw_line(
				Vector2(cos(a), sin(a)) * (radius * 0.72),
				Vector2(cos(a), sin(a)) * (radius * 1.18),
				Color(1.0, 0.84, 0.36, 0.68),
				5.0,
				true
			)


class LeafPetalProp extends Node2D:
	var length: float = 22.0
	var fill_color: Color = COL_MINT

	func _draw() -> void:
		var pts := PackedVector2Array([
			Vector2(-length * 0.5, 0),
			Vector2(0, -length * 0.45),
			Vector2(length * 0.5, 0),
			Vector2(0, length * 0.45),
		])
		draw_colored_polygon(pts, fill_color)
		var rim := PackedVector2Array(pts)
		rim.append(pts[0])
		draw_polyline(rim, COL_INK, 2.2, true)
