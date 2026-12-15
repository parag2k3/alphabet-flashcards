extends SceneTree

## Headless Automated Verification Suite for Toybox Storybook — Alphabet Flashcards.
## Run with: godot --headless --path . --script res://tests/run_tests.gd

var _passed: int = 0
var _failed: int = 0


func _assert(cond: bool, msg: String) -> void:
	if cond:
		_passed += 1
	else:
		_failed += 1
		push_error("FAIL: " + msg)
		print("FAIL: " + msg)


func _initialize() -> void:
	print("=== Alphabet Flashcards Automated Verification ===")
	_test_catalog_and_assets()
	_test_deck_alphabetical_and_shuffle()
	_test_three_card_progression()
	_test_palm_rejection_and_multitouch()
	_test_hitbox_tolerance()
	_test_settings_roundtrip()

	print("RESULTS: %d passed, %d failed" % [_passed, _failed])
	quit(0 if _failed == 0 else 1)


func _test_catalog_and_assets() -> void:
	var letters := AlphabetCatalog.get_all_letters()
	_assert(letters.size() == 26, "Catalog must have 26 letters (got %d)" % letters.size())

	var seen_letters := {}
	var total_cards := 0
	for entry in letters:
		var l: String = str(entry["letter"])
		seen_letters[l] = true
		_assert(FileAccess.file_exists(str(entry["voice_letter"])), "Missing letter voice: %s" % entry["voice_letter"])
		_assert(FileAccess.file_exists(str(entry["voice_phonics"])), "Missing phonics voice: %s" % entry["voice_phonics"])

		var cards: Array = entry["cards"]
		_assert(cards.size() == 3, "Letter %s must have 3 cards" % l)
		var cats := {}
		for c in cards:
			total_cards += 1
			cats[str(c["category"])] = true
			var word: String = str(c["word"])
			var fidx: int = int(c["focus_char_index"])
			_assert(fidx >= 0 and fidx < word.length(), "Invalid focus index for %s" % word)
			_assert(word.substr(fidx, 1).to_upper() == l, "Focus char mismatch for %s on letter %s" % [word, l])
			_assert(FileAccess.file_exists(str(c["art_path"])), "Missing card art: %s" % c["art_path"])
			_assert(FileAccess.file_exists(str(c["voice_card"])), "Missing card voice: %s" % c["voice_card"])
			_assert(FileAccess.file_exists(str(c["voice_word"])), "Missing word voice: %s" % c["voice_word"])
			_assert(FileAccess.file_exists(str(c["voice_find"])), "Missing find voice: %s" % c["voice_find"])

			var bb := AlphabetCatalog.format_word_bbcode(word, fidx, "both")
			_assert(bb.contains("[color=#E86F5C]"), "BBCode must highlight focus letter for %s" % word)
		_assert(cats.has("food") and cats.has("nature") and cats.has("thing"), "Letter %s must have food, nature, and thing" % l)

	_assert(seen_letters.size() == 26, "All 26 unique letters A-Z must exist")
	_assert(total_cards == 78, "Must have 78 total flashcards")

	# Verify studio SFX + BGM + celebration voices
	for sfx_name in ["card_tap_1", "card_tap_2", "card_tap_3", "card_replay", "letter_tap", "letter_complete", "page_turn", "bubble_pop", "bgm_playroom"]:
		var p := "res://assets/audio/sfx/%s.ogg" % sfx_name
		_assert(FileAccess.file_exists(p), "Missing studio SFX/BGM: %s" % p)
	for i in range(1, 7):
		var cp := "res://assets/audio/voice/celebrate_%d.ogg" % i
		_assert(FileAccess.file_exists(cp), "Missing celebration voice: %s" % cp)


func _test_deck_alphabetical_and_shuffle() -> void:
	# Alphabetical A -> Z
	var d_alpha := DeckController.new(false)
	for i in range(26):
		_assert(d_alpha.get_current_letter_index() == i, "Alphabetical order mismatch at %d" % i)
		d_alpha.advance_next()
	_assert(d_alpha.get_current_letter_index() == 0, "Alphabetical deck must wrap cleanly to A")

	# Shuffled covers all 26 unique letters without duplicates before repeating
	var d_shuf := DeckController.new(true)
	var visited := {}
	for _i in range(26):
		visited[d_shuf.get_current_letter_index()] = true
		d_shuf.advance_next()
	_assert(visited.size() == 26, "Shuffled deck must visit all 26 letters once per cycle")

	# Toggling shuffle preserves current letter seamlessly
	d_alpha.jump_to_letter_index(23)  # X
	_assert(d_alpha.get_current_letter_index() == 23, "Jump to X must land on index 23")
	d_alpha.set_shuffled(true)
	_assert(d_alpha.get_current_letter_index() == 23, "Enabling shuffle must keep current letter X active")


func _test_three_card_progression() -> void:
	var deck := DeckController.new(false)
	_assert(not deck.is_letter_complete(), "Fresh letter must not be complete")
	_assert(deck.mark_card_discovered(0) == true, "First tap on card 0 must be new")
	_assert(deck.mark_card_discovered(0) == false, "Repeat tap on card 0 must not be new")
	_assert(deck.mark_card_discovered(0) == false, "Third tap on card 0 must not complete letter")
	_assert(not deck.is_letter_complete(), "Tapping same card 3x must NOT complete letter")
	_assert(deck.get_discovered_count() == 1, "Discovered count must stay 1")

	_assert(deck.mark_card_discovered(2) == true, "Tap on card 2 must be new")
	_assert(not deck.is_letter_complete(), "2 of 3 cards must not complete letter")
	_assert(deck.mark_card_discovered(1) == true, "Tap on card 1 must be new")
	_assert(deck.is_letter_complete(), "All 3 distinct cards discovered must complete letter")


func _test_palm_rejection_and_multitouch() -> void:
	var deck := DeckController.new(false)
	var vp := Vector2(2560.0, 1600.0)

	# Edge touches within 48px must be rejected
	_assert(deck.register_touch_start(0, Vector2(20.0, 800.0), vp) == false, "Left edge palm touch must be rejected")
	_assert(deck.register_touch_start(1, Vector2(2540.0, 800.0), vp) == false, "Right edge palm touch must be rejected")
	_assert(deck.register_touch_start(2, Vector2(1280.0, 30.0), vp) == false, "Top edge palm touch must be rejected")
	_assert(deck.register_touch_start(3, Vector2(1280.0, 1580.0), vp) == false, "Bottom edge palm touch must be rejected")

	# Up to 5 simultaneous interior touches allowed
	for idx in range(5):
		var ok := deck.register_touch_start(idx, Vector2(400.0 + idx * 120.0, 800.0), vp)
		_assert(ok, "Interior touch %d should be accepted" % idx)
	_assert(deck.register_touch_start(5, Vector2(1200.0, 800.0), vp) == false, "6th simultaneous touch must be ignored cleanly")
	deck.register_touch_end(2)
	_assert(deck.register_touch_start(5, Vector2(1200.0, 800.0), vp) == true, "Releasing a finger frees slot for new touch")


func _test_hitbox_tolerance() -> void:
	var tile := FlashcardTile.new()
	tile.size = FlashcardTile.CARD_SIZE
	tile.position = Vector2(200.0, 300.0)
	var hit := tile.get_forgiving_hit_rect()
	_assert(hit.size.x >= FlashcardTile.CARD_SIZE.x * 1.25 - 0.1, "Hitbox width must be >= 1.25x visual bounds")
	_assert(hit.size.y >= FlashcardTile.CARD_SIZE.y * 1.25 - 0.1, "Hitbox height must be >= 1.25x visual bounds")
	_assert(hit.size.x >= 120.0 and hit.size.y >= 120.0, "Hitbox must be >= 120x120 px")
	_assert(tile.contains_point_forgiving(Vector2(170.0, 400.0)), "Slightly outside left edge must register inside forgiving hitbox")
	tile.free()


func _test_settings_roundtrip() -> void:
	var tmp_path := "user://test_alphabet_settings_roundtrip.cfg"
	var script_res := load("res://scripts/app_settings.gd") as GDScript
	var s1: Node = script_res.new()
	s1.shuffled_order = true
	s1.letter_case = "lower"
	s1.voice_style = "phonics"
	s1.auto_advance = false
	s1.show_word_labels = false
	s1.show_jump_bar = true
	s1.play_mode = "find_it"
	s1.haptics_enabled = false
	_assert(s1.save_settings(tmp_path) == OK, "Settings save must return OK")

	var s2: Node = script_res.new()
	_assert(s2.load_settings(tmp_path) == OK, "Settings load must return OK")
	_assert(s2.shuffled_order == true, "Roundtrip shuffled_order")
	_assert(s2.letter_case == "lower", "Roundtrip letter_case")
	_assert(s2.voice_style == "phonics", "Roundtrip voice_style")
	_assert(s2.auto_advance == false, "Roundtrip auto_advance")
	_assert(s2.show_word_labels == false, "Roundtrip show_word_labels")
	_assert(s2.show_jump_bar == true, "Roundtrip show_jump_bar")
	_assert(s2.play_mode == "find_it", "Roundtrip play_mode")
	_assert(s2.haptics_enabled == false, "Roundtrip haptics_enabled")
	s1.free()
	s2.free()
	DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp_path))
