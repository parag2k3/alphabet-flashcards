class_name DeckController
extends RefCounted

## Pure testable deck & progression controller for Alphabet Flashcards:
## - Alphabetical (A -> Z) and Fisher-Yates Shuffled order (all 26 before repeating)
## - Tracks discovered cards per letter (0..2) so tapping the same card 3x never skips
## - Manages optional "Find It!" target queue
## - Provides 48px border palm-rejection & 5-finger active touch tracking helpers

const EDGE_PALM_MARGIN_PX: float = 48.0
const MAX_ACTIVE_TOUCHES: int = 5

var shuffled: bool = false
var deck_indices: Array[int] = []
var cursor: int = 0
var discovered_mask: Dictionary = {}  # card_index (0..2) -> true
var find_it_target_index: int = -1
var active_touches: Dictionary = {}   # touch_index -> Vector2


func _init(start_shuffled: bool = false) -> void:
	shuffled = start_shuffled
	rebuild_deck(0)


func rebuild_deck(keep_letter_index: int = -1) -> void:
	deck_indices.clear()
	for i in range(26):
		deck_indices.append(i)
	if shuffled:
		_fisher_yates_shuffle(deck_indices)
	if keep_letter_index >= 0 and keep_letter_index < 26:
		var found := deck_indices.find(keep_letter_index)
		if found != -1:
			# Place current letter at index 0 so toggling shuffle feels seamless
			var tmp: int = deck_indices[0]
			deck_indices[0] = deck_indices[found]
			deck_indices[found] = tmp
		cursor = 0
	else:
		cursor = 0


func set_shuffled(enable: bool) -> void:
	if shuffled == enable:
		return
	var cur := get_current_letter_index()
	shuffled = enable
	rebuild_deck(cur)


func get_current_letter_index() -> int:
	if deck_indices.is_empty():
		return 0
	return deck_indices[cursor % deck_indices.size()]


func get_current_letter_data() -> Dictionary:
	var all_letters := AlphabetCatalog.get_all_letters()
	return all_letters[get_current_letter_index()]


func reset_current_letter_progress() -> void:
	discovered_mask.clear()
	pick_next_find_it_target()


func mark_card_discovered(card_idx: int) -> bool:
	if card_idx < 0 or card_idx > 2:
		return false
	var was_new := not bool(discovered_mask.get(card_idx, false))
	discovered_mask[card_idx] = true
	if card_idx == find_it_target_index:
		pick_next_find_it_target()
	return was_new


func get_discovered_count() -> int:
	return discovered_mask.size()


func is_card_discovered(card_idx: int) -> bool:
	return bool(discovered_mask.get(card_idx, false))


func is_letter_complete() -> bool:
	return discovered_mask.size() >= 3


func get_first_undiscovered_card() -> int:
	for i in range(3):
		if not is_card_discovered(i):
			return i
	return -1


func pick_next_find_it_target() -> int:
	var remaining: Array[int] = []
	for i in range(3):
		if not is_card_discovered(i):
			remaining.append(i)
	if remaining.is_empty():
		find_it_target_index = -1
		return -1
	find_it_target_index = remaining[randi() % remaining.size()]
	return find_it_target_index


func advance_next() -> int:
	cursor += 1
	if cursor >= deck_indices.size():
		cursor = 0
		if shuffled:
			var prev := deck_indices[deck_indices.size() - 1]
			_fisher_yates_shuffle(deck_indices)
			if deck_indices[0] == prev and deck_indices.size() > 1:
				var tmp := deck_indices[0]
				deck_indices[0] = deck_indices[1]
				deck_indices[1] = tmp
	reset_current_letter_progress()
	return get_current_letter_index()


func advance_prev() -> int:
	cursor = (cursor - 1 + deck_indices.size()) % deck_indices.size()
	reset_current_letter_progress()
	return get_current_letter_index()


func jump_to_letter_index(letter_idx: int) -> int:
	if letter_idx < 0 or letter_idx >= 26:
		return get_current_letter_index()
	var pos := deck_indices.find(letter_idx)
	if pos != -1:
		cursor = pos
	else:
		rebuild_deck(letter_idx)
	reset_current_letter_progress()
	return get_current_letter_index()


func is_edge_palm_touch(pos: Vector2, viewport_size: Vector2) -> bool:
	if viewport_size.x <= EDGE_PALM_MARGIN_PX * 2.0 or viewport_size.y <= EDGE_PALM_MARGIN_PX * 2.0:
		return false
	return (
		pos.x < EDGE_PALM_MARGIN_PX
		or pos.x > viewport_size.x - EDGE_PALM_MARGIN_PX
		or pos.y < EDGE_PALM_MARGIN_PX
		or pos.y > viewport_size.y - EDGE_PALM_MARGIN_PX
	)


func register_touch_start(touch_index: int, pos: Vector2, viewport_size: Vector2) -> bool:
	if is_edge_palm_touch(pos, viewport_size):
		return false
	if not active_touches.has(touch_index) and active_touches.size() >= MAX_ACTIVE_TOUCHES:
		return false
	active_touches[touch_index] = pos
	return true


func register_touch_end(touch_index: int) -> void:
	active_touches.erase(touch_index)


static func _fisher_yates_shuffle(arr: Array[int]) -> void:
	for i in range(arr.size() - 1, 0, -1):
		var j := randi() % (i + 1)
		var tmp := arr[i]
		arr[i] = arr[j]
		arr[j] = tmp
