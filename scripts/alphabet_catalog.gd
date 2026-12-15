class_name AlphabetCatalog
extends RefCounted

## Complete A-Z 78-card toddler curriculum (ages 2-4):
## Each letter features 1 Food, 1 Animal/Plant, and 1 Everyday Thing,
## with bespoke victory animation presets and toddler-friendly tricky letter handling.

const CATEGORY_COLORS := {
	"food": Color("#E86F5C"),    # Coral Red
	"nature": Color("#68C294"),  # Meadow Mint
	"thing": Color("#4FA3B8"),   # Sky Teal
}

const CATEGORY_LABELS := {
	"food": "Food",
	"nature": "Animal & Plant",
	"thing": "Thing",
}

const CATEGORY_BADGES := {
	"food": "res://assets/art/ui/badge_food.png",
	"nature": "res://assets/art/ui/badge_nature.png",
	"thing": "res://assets/art/ui/badge_thing.png",
}

static var _cached_letters: Array[Dictionary] = []


static func get_all_letters() -> Array[Dictionary]:
	if not _cached_letters.is_empty():
		return _cached_letters

	var raw: Array[Array] = [
		["A", [
			["a_apple", "food", "Apple", 0, "bite_crunch"],
			["a_alligator", "nature", "Alligator", 0, "chomp_wag"],
			["a_airplane", "thing", "Airplane", 0, "zoom_loop"],
		]],
		["B", [
			["b_banana", "food", "Banana", 0, "peel_dance"],
			["b_bear", "nature", "Bear", 0, "tail_wag_hearts"],
			["b_ball", "thing", "Ball", 0, "bouncy_hop"],
		]],
		["C", [
			["c_cookie", "food", "Cookie", 0, "bite_crunch"],
			["c_cat", "nature", "Cat", 0, "musical_strum"],
			["c_car", "thing", "Car", 0, "roll_zoom"],
		]],
		["D", [
			["d_donut", "food", "Donut", 0, "sprinkle_rain"],
			["d_dog", "nature", "Dog", 0, "tail_wag_hearts"],
			["d_drum", "thing", "Drum", 0, "musical_strum"],
		]],
		["E", [
			["e_egg", "food", "Egg", 0, "wiggle_pop"],
			["e_elephant", "nature", "Elephant", 0, "water_spout"],
			["e_excavator", "thing", "Excavator", 0, "steam_chug"],
		]],
		["F", [
			["f_fries", "food", "Fries", 0, "sprinkle_rain"],
			["f_frog", "nature", "Frog", 0, "bouncy_hop"],
			["f_fire_truck", "thing", "Fire Truck", 0, "roll_zoom"],
		]],
		["G", [
			["g_grapes", "food", "Grapes", 0, "wiggle_pop"],
			["g_goat", "nature", "Goat", 0, "bouncy_hop"],
			["g_guitar", "thing", "Guitar", 0, "musical_strum"],
		]],
		["H", [
			["h_honey", "food", "Honey", 0, "sparkle_spin"],
			["h_horse", "nature", "Horse", 0, "bouncy_hop"],
			["h_hat", "thing", "Hat", 0, "box_pop_surprise"],
		]],
		["I", [
			["i_ice_cream", "food", "Ice Cream", 0, "sprinkle_rain"],
			["i_inchworm", "nature", "Inchworm", 0, "peel_dance"],
			["i_igloo", "thing", "Igloo", 0, "snow_drift"],
		]],
		["J", [
			["j_juice", "food", "Juice", 0, "water_spout"],
			["j_jellyfish", "nature", "Jellyfish", 0, "float_bob"],
			["j_jacket", "thing", "Jacket", 0, "wiggle_pop"],
		]],
		["K", [
			["k_kiwi", "food", "Kiwi", 0, "sparkle_spin"],
			["k_kangaroo", "nature", "Kangaroo", 0, "bouncy_hop"],
			["k_kite", "thing", "Kite", 0, "zoom_loop"],
		]],
		["L", [
			["l_lemon", "food", "Lemon", 0, "sparkle_spin"],
			["l_lion", "nature", "Lion", 0, "chomp_wag"],
			["l_lamp", "thing", "Lamp", 0, "warm_glow"],
		]],
		["M", [
			["m_milk", "food", "Milk", 0, "water_spout"],
			["m_monkey", "nature", "Monkey", 0, "bouncy_hop"],
			["m_moon", "thing", "Moon", 0, "cradle_twinkle"],
		]],
		["N", [
			["n_noodles", "food", "Noodles", 0, "steam_chug"],
			["n_narwhal", "nature", "Narwhal", 0, "water_spout"],
			["n_nest", "thing", "Nest", 0, "musical_strum"],
		]],
		["O", [
			["o_orange", "food", "Orange", 0, "sparkle_spin"],
			["o_octopus", "nature", "Octopus", 0, "float_bob"],
			["o_oven", "thing", "Oven", 0, "warm_glow"],
		]],
		["P", [
			["p_pizza", "food", "Pizza", 0, "steam_chug"],
			["p_penguin", "nature", "Penguin", 0, "snow_drift"],
			["p_pillow", "thing", "Pillow", 0, "cradle_twinkle"],
		]],
		["Q", [
			["q_quesadilla", "food", "Quesadilla", 0, "bite_crunch"],
			["q_queen_bee", "nature", "Queen Bee", 0, "zoom_loop"],
			["q_quilt", "thing", "Quilt", 0, "cradle_twinkle"],
		]],
		["R", [
			["r_raspberries", "food", "Raspberries", 0, "wiggle_pop"],
			["r_rabbit", "nature", "Rabbit", 0, "bouncy_hop"],
			["r_rocket", "thing", "Rocket", 0, "rocket_blast"],
		]],
		["S", [
			["s_strawberry", "food", "Strawberry", 0, "bite_crunch"],
			["s_sunflower", "nature", "Sunflower", 0, "flower_bloom"],
			["s_star", "thing", "Star", 0, "sparkle_spin"],
		]],
		["T", [
			["t_taco", "food", "Taco", 0, "sprinkle_rain"],
			["t_turtle", "nature", "Turtle", 0, "wiggle_pop"],
			["t_train", "thing", "Train", 0, "steam_chug"],
		]],
		["U", [
			["u_upside_down_cake", "food", "Upside-Down Cake", 0, "upside_down_flip"],
			["u_unicorn", "nature", "Unicorn", 0, "tail_wag_hearts"],
			["u_umbrella", "thing", "Umbrella", 0, "umbrella_raindrops"],
		]],
		["V", [
			["v_veggies", "food", "Veggies", 0, "flower_bloom"],
			["v_violet", "nature", "Violet", 0, "flower_bloom"],
			["v_van", "thing", "Van", 0, "roll_zoom"],
		]],
		["W", [
			["w_watermelon", "food", "Watermelon", 0, "bite_crunch"],
			["w_whale", "nature", "Whale", 0, "water_spout"],
			["w_wagon", "thing", "Wagon", 0, "roll_zoom"],
		]],
		["X", [
			["x_mix", "food", "Mix", 2, "sprinkle_rain"],
			["x_fox", "nature", "Fox", 2, "tail_wag_hearts"],
			["x_box", "thing", "Box", 2, "box_pop_surprise"],
		]],
		["Y", [
			["y_yogurt", "food", "Yogurt", 0, "sprinkle_rain"],
			["y_yak", "nature", "Yak", 0, "bouncy_hop"],
			["y_yarn", "thing", "Yarn", 0, "sparkle_spin"],
		]],
		["Z", [
			["z_zucchini", "food", "Zucchini", 0, "peel_dance"],
			["z_zebra", "nature", "Zebra", 0, "bouncy_hop"],
			["z_zipper", "thing", "Zipper", 0, "zipper_slide"],
		]],
	]

	for entry in raw:
		var letter: String = str(entry[0])
		var lower: String = letter.to_lower()
		var cards_out: Array[Dictionary] = []
		for c in entry[1]:
			var cid: String = str(c[0])
			var cat: String = str(c[1])
			var word: String = str(c[2])
			var focus_idx: int = int(c[3])
			var anim: String = str(c[4])
			cards_out.append({
				"id": cid,
				"letter": letter,
				"category": cat,
				"word": word,
				"focus_char_index": focus_idx,
				"art_path": "res://assets/art/cards/%s.png" % cid,
				"voice_card": "res://assets/audio/voice/card_%s.ogg" % cid,
				"voice_word": "res://assets/audio/voice/word_%s.ogg" % cid,
				"voice_find": "res://assets/audio/voice/find_%s.ogg" % cid,
				"anim_preset": anim,
			})
		_cached_letters.append({
			"letter": letter,
			"lower": lower,
			"voice_letter": "res://assets/audio/voice/letter_%s.ogg" % lower,
			"voice_phonics": "res://assets/audio/voice/phonics_%s.ogg" % lower,
			"cards": cards_out,
		})

	return _cached_letters


static func format_letter_display(letter: String, case_mode: String) -> String:
	var up := letter.to_upper()
	var lo := letter.to_lower()
	match case_mode:
		"upper":
			return up
		"lower":
			return lo
		_:
			return "%s %s" % [up, lo]


static func format_word_bbcode(word: String, focus_index: int, case_mode: String) -> String:
	var shown := word
	if case_mode == "upper":
		shown = word.to_upper()
	elif case_mode == "lower":
		shown = word.to_lower()

	if focus_index < 0 or focus_index >= shown.length():
		return "[center]%s[/center]" % shown
	var before := shown.substr(0, focus_index)
	var ch := shown.substr(focus_index, 1)
	var after := shown.substr(focus_index + 1)
	return "[center]%s[color=#E86F5C][b]%s[/b][/color]%s[/center]" % [before, ch, after]
