class_name CardVictoryAnimator
extends RefCounted

## Plays expressive, 60 FPS storybook victory animations directly on a card's
## illustration rig (`art_rig: Node2D`) and prop layer (`fx_layer: Node2D`).

const PALETTE := [
	Color("#E86F5C"),
	Color("#F4B860"),
	Color("#68C294"),
	Color("#4FA3B8"),
	Color("#9B7EBD"),
]


static func play(host: Node, art_rig: Node2D, fx_layer: Node2D, preset: String) -> Tween:
	# Clean any previous leftover props cleanly
	for child in fx_layer.get_children():
		child.queue_free()

	art_rig.position = Vector2.ZERO
	art_rig.rotation = 0.0
	art_rig.scale = Vector2.ONE
	art_rig.modulate = Color.WHITE

	var tw: Tween = host.create_tween()
	match preset:
		"bite_crunch":
			_anim_bite_crunch(host, tw, art_rig, fx_layer)
		"chomp_wag":
			_anim_chomp_wag(host, tw, art_rig, fx_layer)
		"zoom_loop":
			_anim_zoom_loop(host, tw, art_rig, fx_layer)
		"peel_dance":
			_anim_peel_dance(host, tw, art_rig, fx_layer)
		"tail_wag_hearts":
			_anim_tail_wag_hearts(host, tw, art_rig, fx_layer)
		"bouncy_hop":
			_anim_bouncy_hop(host, tw, art_rig, fx_layer)
		"musical_strum":
			_anim_musical_strum(host, tw, art_rig, fx_layer)
		"roll_zoom":
			_anim_roll_zoom(host, tw, art_rig, fx_layer)
		"sprinkle_rain":
			_anim_sprinkle_rain(host, tw, art_rig, fx_layer)
		"wiggle_pop":
			_anim_wiggle_pop(host, tw, art_rig, fx_layer)
		"water_spout":
			_anim_water_spout(host, tw, art_rig, fx_layer)
		"steam_chug":
			_anim_steam_chug(host, tw, art_rig, fx_layer)
		"sparkle_spin":
			_anim_sparkle_spin(host, tw, art_rig, fx_layer)
		"box_pop_surprise":
			_anim_box_pop_surprise(host, tw, art_rig, fx_layer)
		"snow_drift":
			_anim_snow_drift(host, tw, art_rig, fx_layer)
		"float_bob":
			_anim_float_bob(host, tw, art_rig, fx_layer)
		"warm_glow":
			_anim_warm_glow(host, tw, art_rig, fx_layer)
		"cradle_twinkle":
			_anim_cradle_twinkle(host, tw, art_rig, fx_layer)
		"rocket_blast":
			_anim_rocket_blast(host, tw, art_rig, fx_layer)
		"flower_bloom":
			_anim_flower_bloom(host, tw, art_rig, fx_layer)
		"upside_down_flip":
			_anim_upside_down_flip(host, tw, art_rig, fx_layer)
		"umbrella_raindrops":
			_anim_umbrella_raindrops(host, tw, art_rig, fx_layer)
		"zipper_slide":
			_anim_zipper_slide(host, tw, art_rig, fx_layer)
		_:
			_anim_sparkle_spin(host, tw, art_rig, fx_layer)
	return tw


static func _spawn_burst(host: Node, fx_layer: Node2D, kind: String, count: int, origin := Vector2.ZERO, spread_r := 155.0, upward_bias := -55.0) -> void:
	for i in range(count):
		var prop: Node2D = null
		var col: Color = PALETTE[i % PALETTE.size()]
		match kind:
			"star":
				var p := VictoryProps.SparkleStarProp.new()
				p.outer_r = randf_range(14.0, 24.0)
				p.fill_color = col
				prop = p
			"heart":
				var p := VictoryProps.HeartProp.new()
				p.radius = randf_range(14.0, 22.0)
				p.fill_color = Color("#E86F5C") if (i % 2 == 0) else Color("#F292A6")
				prop = p
			"note":
				var p := VictoryProps.MusicNoteProp.new()
				p.fill_color = col
				prop = p
			"drop":
				var p := VictoryProps.WaterDropProp.new()
				p.radius = randf_range(11.0, 17.0)
				prop = p
			"steam":
				var p := VictoryProps.SteamPuffProp.new()
				p.radius = randf_range(16.0, 26.0)
				prop = p
			"sprinkle":
				var p := VictoryProps.SprinkleProp.new()
				p.length = randf_range(18.0, 28.0)
				p.fill_color = col
				prop = p
			"snow":
				var p := VictoryProps.SnowflakeProp.new()
				p.radius = randf_range(12.0, 19.0)
				prop = p
			"leaf":
				var p := VictoryProps.LeafPetalProp.new()
				p.length = randf_range(18.0, 28.0)
				p.fill_color = col
				prop = p
			_:
				var p := VictoryProps.SparkleStarProp.new()
				p.fill_color = col
				prop = p

		prop.position = origin + Vector2(randf_range(-28.0, 28.0), randf_range(-20.0, 20.0))
		prop.scale = Vector2(0.15, 0.15)
		fx_layer.add_child(prop)

		var ang: float = (float(i) / maxf(float(count), 1.0)) * TAU + randf_range(-0.28, 0.28)
		var dist: float = randf_range(spread_r * 0.55, spread_r)
		var dest := origin + Vector2(cos(ang) * dist, sin(ang) * dist + upward_bias)
		var delay: float = float(i) * 0.045

		var ptw: Tween = host.create_tween()
		ptw.tween_interval(delay)
		ptw.set_parallel(true)
		ptw.tween_property(prop, "position", dest, 0.85).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
		ptw.tween_property(prop, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		ptw.tween_property(prop, "rotation", randf_range(-1.4, 1.4), 0.85)
		ptw.tween_property(prop, "modulate:a", 0.0, 0.45).set_delay(0.55)
		ptw.set_parallel(false)
		ptw.tween_callback(prop.queue_free)


static func _anim_bite_crunch(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	# Happy chomp-bounce + crunchy sparkles!
	tw.tween_property(rig, "scale", Vector2(1.18, 0.86), 0.14).set_trans(Tween.TRANS_SINE)
	tw.tween_callback(func() -> void: _spawn_burst(host, fx, "star", 8, Vector2(0, -15), 150.0, -45.0))
	tw.tween_property(rig, "scale", Vector2(0.92, 1.18), 0.16).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "position:y", -36.0, 0.18).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_property(rig, "rotation_degrees", -10.0, 0.14)
	tw.tween_property(rig, "rotation_degrees", 10.0, 0.16)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.14)
	tw.parallel().tween_property(rig, "position:y", 0.0, 0.22).set_trans(Tween.TRANS_BOUNCE)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.22).set_trans(Tween.TRANS_ELASTIC)


static func _anim_chomp_wag(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 7, Vector2(0, -10), 145.0, -40.0)
	for i in range(3):
		tw.tween_property(rig, "scale", Vector2(1.14, 0.90), 0.13)
		tw.parallel().tween_property(rig, "rotation_degrees", -9.0 if i % 2 == 0 else 9.0, 0.13)
		tw.tween_property(rig, "scale", Vector2(0.95, 1.12), 0.13)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.16)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.18).set_trans(Tween.TRANS_BACK)


static func _anim_zoom_loop(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "steam", 6, Vector2(-50, 20), 130.0, -25.0)
	tw.tween_property(rig, "position", Vector2(46, -42), 0.25).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "rotation_degrees", -18.0, 0.25)
	tw.parallel().tween_property(rig, "scale", Vector2(1.14, 1.14), 0.25)
	tw.tween_callback(func() -> void: _spawn_burst(host, fx, "star", 6, Vector2(20, -25), 145.0, -35.0))
	tw.tween_property(rig, "position", Vector2(-38, -28), 0.30).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "rotation_degrees", 14.0, 0.30)
	tw.tween_property(rig, "position", Vector2.ZERO, 0.32).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "rotation_degrees", 0.0, 0.30)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.28)


static func _anim_peel_dance(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 7, Vector2(0, -20), 145.0, -45.0)
	for dir in [-1.0, 1.0, -0.7, 0.7]:
		tw.tween_property(rig, "rotation_degrees", dir * 16.0, 0.15).set_trans(Tween.TRANS_SINE)
		tw.parallel().tween_property(rig, "position:y", -18.0, 0.15)
		tw.parallel().tween_property(rig, "scale", Vector2(1.08, 0.94), 0.15)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.20)
	tw.parallel().tween_property(rig, "position:y", 0.0, 0.20)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.20)


static func _anim_tail_wag_hearts(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "heart", 8, Vector2(0, -30), 155.0, -65.0)
	tw.tween_property(rig, "scale", Vector2(1.12, 0.90), 0.12)
	tw.tween_property(rig, "position:y", -32.0, 0.20).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(rig, "scale", Vector2(0.95, 1.12), 0.20)
	for deg in [-10.0, 10.0, -6.0, 0.0]:
		tw.tween_property(rig, "rotation_degrees", deg, 0.13)
	tw.parallel().tween_property(rig, "position:y", 0.0, 0.24).set_trans(Tween.TRANS_BOUNCE)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.22)


static func _anim_bouncy_hop(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 8, Vector2(0, 10), 150.0, -50.0)
	for h in [-62.0, -40.0, -20.0]:
		tw.tween_property(rig, "scale", Vector2(1.16, 0.84), 0.09)
		tw.tween_property(rig, "position:y", h, 0.16).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
		tw.parallel().tween_property(rig, "scale", Vector2(0.92, 1.14), 0.16)
		tw.tween_property(rig, "position:y", 0.0, 0.15).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
		tw.parallel().tween_property(rig, "scale", Vector2(1.08, 0.92), 0.15)
	tw.tween_property(rig, "scale", Vector2.ONE, 0.16).set_trans(Tween.TRANS_ELASTIC)


static func _anim_musical_strum(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "note", 8, Vector2(0, -25), 160.0, -70.0)
	for deg in [-12.0, 12.0, -9.0, 9.0, 0.0]:
		tw.tween_property(rig, "rotation_degrees", deg, 0.13).set_trans(Tween.TRANS_SINE)
		tw.parallel().tween_property(rig, "scale", Vector2(1.12, 1.12) if absf(deg) > 1.0 else Vector2.ONE, 0.13)


static func _anim_roll_zoom(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "steam", 6, Vector2(-70, 50), 115.0, -35.0)
	tw.tween_property(rig, "position:x", -26.0, 0.16).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "rotation_degrees", -6.0, 0.16)
	tw.tween_property(rig, "position:x", 48.0, 0.28).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(rig, "rotation_degrees", 7.0, 0.28)
	tw.parallel().tween_property(rig, "scale", Vector2(1.10, 0.94), 0.28)
	tw.tween_callback(func() -> void: _spawn_burst(host, fx, "star", 6, Vector2(30, -20), 140.0, -35.0))
	tw.tween_property(rig, "position:x", 0.0, 0.30).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "rotation_degrees", 0.0, 0.28)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.28)


static func _anim_sprinkle_rain(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "sprinkle", 12, Vector2(0, -45), 165.0, -30.0)
	tw.tween_property(rig, "scale", Vector2(1.16, 1.16), 0.22).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "rotation_degrees", 14.0, 0.22)
	tw.tween_property(rig, "rotation_degrees", -14.0, 0.26).set_trans(Tween.TRANS_SINE)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.24)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.26).set_trans(Tween.TRANS_ELASTIC)


static func _anim_wiggle_pop(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 7, Vector2(0, -15), 145.0, -40.0)
	for deg in [-14.0, 14.0, -10.0, 10.0]:
		tw.tween_property(rig, "rotation_degrees", deg, 0.11)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.14)
	tw.parallel().tween_property(rig, "scale", Vector2(1.18, 1.18), 0.16).set_trans(Tween.TRANS_BACK)
	tw.tween_property(rig, "scale", Vector2.ONE, 0.22).set_trans(Tween.TRANS_ELASTIC)


static func _anim_water_spout(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "drop", 10, Vector2(0, -65), 165.0, -85.0)
	tw.tween_property(rig, "position:y", -28.0, 0.22).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "scale", Vector2(1.12, 1.08), 0.22)
	tw.tween_property(rig, "rotation_degrees", -8.0, 0.18)
	tw.tween_property(rig, "rotation_degrees", 8.0, 0.20)
	tw.tween_property(rig, "position:y", 0.0, 0.26).set_trans(Tween.TRANS_BOUNCE)
	tw.parallel().tween_property(rig, "rotation_degrees", 0.0, 0.22)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.22)


static func _anim_steam_chug(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "steam", 8, Vector2(15, -65), 145.0, -90.0)
	for _i in range(3):
		tw.tween_property(rig, "scale", Vector2(1.08, 0.92), 0.12)
		tw.parallel().tween_property(rig, "position:y", 8.0, 0.12)
		tw.tween_property(rig, "scale", Vector2(0.96, 1.10), 0.14)
		tw.parallel().tween_property(rig, "position:y", -18.0, 0.14)
	tw.tween_property(rig, "position:y", 0.0, 0.18)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.18)


static func _anim_sparkle_spin(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 10, Vector2.ZERO, 165.0, -35.0)
	tw.tween_property(rig, "scale", Vector2(1.18, 1.18), 0.24).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "rotation_degrees", 360.0, 0.72).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(rig, "scale", Vector2.ONE, 0.24).set_trans(Tween.TRANS_ELASTIC)
	tw.tween_callback(func() -> void: rig.rotation_degrees = 0.0)


static func _anim_box_pop_surprise(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	tw.tween_property(rig, "scale", Vector2(1.20, 0.78), 0.15).set_trans(Tween.TRANS_SINE)
	tw.tween_callback(func() -> void:
		_spawn_burst(host, fx, "star", 9, Vector2(0, -55), 170.0, -85.0)
		_spawn_burst(host, fx, "sprinkle", 8, Vector2(0, -50), 155.0, -65.0)
	)
	tw.tween_property(rig, "scale", Vector2(0.90, 1.22), 0.18).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "position:y", -42.0, 0.20).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_property(rig, "position:y", 0.0, 0.28).set_trans(Tween.TRANS_BOUNCE)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.28).set_trans(Tween.TRANS_ELASTIC)


static func _anim_snow_drift(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "snow", 10, Vector2(0, -65), 165.0, 15.0)
	tw.tween_property(rig, "scale", Vector2(1.12, 1.12), 0.24).set_trans(Tween.TRANS_BACK)
	tw.tween_property(rig, "rotation_degrees", -8.0, 0.20)
	tw.tween_property(rig, "rotation_degrees", 8.0, 0.22)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.20)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.22)


static func _anim_float_bob(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "drop", 8, Vector2(0, 15), 150.0, -75.0)
	tw.tween_property(rig, "position:y", -44.0, 0.32).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "scale", Vector2(0.94, 1.12), 0.32)
	tw.tween_property(rig, "position:y", 10.0, 0.28).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "scale", Vector2(1.08, 0.94), 0.28)
	tw.tween_property(rig, "position:y", 0.0, 0.24).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.24)


static func _anim_warm_glow(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	var halo := VictoryProps.GlowHaloProp.new()
	halo.scale = Vector2(0.2, 0.2)
	fx.add_child(halo)
	var htw: Tween = host.create_tween()
	htw.set_parallel(true)
	htw.tween_property(halo, "scale", Vector2(1.15, 1.15), 0.45).set_trans(Tween.TRANS_BACK)
	htw.tween_property(halo, "rotation_degrees", 60.0, 1.05)
	htw.tween_property(halo, "modulate:a", 0.0, 0.40).set_delay(0.70)
	htw.set_parallel(false)
	htw.tween_callback(halo.queue_free)

	_spawn_burst(host, fx, "star", 7, Vector2(0, -15), 155.0, -40.0)
	tw.tween_property(rig, "scale", Vector2(1.16, 1.16), 0.24).set_trans(Tween.TRANS_BACK)
	tw.tween_property(rig, "scale", Vector2(1.04, 1.04), 0.28)
	tw.tween_property(rig, "scale", Vector2.ONE, 0.28)


static func _anim_cradle_twinkle(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 9, Vector2(0, -25), 160.0, -45.0)
	tw.tween_property(rig, "scale", Vector2(1.12, 1.12), 0.20)
	for deg in [-15.0, 15.0, -9.0, 0.0]:
		tw.tween_property(rig, "rotation_degrees", deg, 0.20).set_trans(Tween.TRANS_SINE)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.22)


static func _anim_rocket_blast(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "steam", 8, Vector2(0, 85), 130.0, 45.0)
	# Rumble before liftoff
	for sx in [-6.0, 6.0, -5.0, 5.0]:
		tw.tween_property(rig, "position:x", sx, 0.05)
	tw.tween_callback(func() -> void: _spawn_burst(host, fx, "star", 8, Vector2(0, -20), 160.0, -70.0))
	tw.tween_property(rig, "position", Vector2(0, -72.0), 0.30).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(rig, "scale", Vector2(1.14, 1.18), 0.30)
	tw.tween_property(rig, "position", Vector2.ZERO, 0.36).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.32)


static func _anim_flower_bloom(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "leaf", 8, Vector2(0, -20), 155.0, -50.0)
	_spawn_burst(host, fx, "star", 5, Vector2(0, -20), 135.0, -40.0)
	tw.tween_property(rig, "scale", Vector2(0.84, 0.84), 0.12)
	tw.tween_property(rig, "scale", Vector2(1.22, 1.22), 0.28).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "rotation_degrees", 12.0, 0.28)
	tw.tween_property(rig, "rotation_degrees", -10.0, 0.22)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.20)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.24).set_trans(Tween.TRANS_ELASTIC)


static func _anim_upside_down_flip(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	# Playful 180-degree flip and flip back for Upside-Down Cake!
	_spawn_burst(host, fx, "star", 9, Vector2(0, -15), 160.0, -45.0)
	tw.tween_property(rig, "position:y", -36.0, 0.20).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.parallel().tween_property(rig, "rotation_degrees", 180.0, 0.34).set_trans(Tween.TRANS_BACK)
	tw.tween_interval(0.28)
	tw.tween_property(rig, "rotation_degrees", 360.0, 0.34).set_trans(Tween.TRANS_BACK)
	tw.parallel().tween_property(rig, "position:y", 0.0, 0.30).set_trans(Tween.TRANS_BOUNCE)
	tw.tween_callback(func() -> void: rig.rotation_degrees = 0.0)


static func _anim_umbrella_raindrops(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "drop", 11, Vector2(0, -75), 175.0, 45.0)
	tw.tween_property(rig, "scale", Vector2(1.20, 0.92), 0.18).set_trans(Tween.TRANS_BACK)
	tw.tween_property(rig, "rotation_degrees", -12.0, 0.20)
	tw.tween_property(rig, "rotation_degrees", 12.0, 0.24)
	tw.tween_property(rig, "rotation_degrees", 0.0, 0.20)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.24)


static func _anim_zipper_slide(host: Node, tw: Tween, rig: Node2D, fx: Node2D) -> void:
	_spawn_burst(host, fx, "star", 8, Vector2(0, 0), 150.0, -40.0)
	tw.tween_property(rig, "scale", Vector2(0.88, 1.18), 0.16)
	tw.parallel().tween_property(rig, "position:y", -24.0, 0.16)
	tw.tween_property(rig, "scale", Vector2(1.16, 0.90), 0.18)
	tw.parallel().tween_property(rig, "position:y", 18.0, 0.18)
	tw.tween_property(rig, "scale", Vector2(0.95, 1.12), 0.16)
	tw.parallel().tween_property(rig, "position:y", -14.0, 0.16)
	tw.tween_property(rig, "position:y", 0.0, 0.20).set_trans(Tween.TRANS_BOUNCE)
	tw.parallel().tween_property(rig, "scale", Vector2.ONE, 0.22)
