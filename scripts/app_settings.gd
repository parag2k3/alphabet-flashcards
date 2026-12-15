extends Node

## Autoload singleton managing persistent parent settings, studio audio buses,
## smooth BGM ducking during voiceovers, haptics, and Android back-gesture lock.

signal settings_changed(key: String)

const SAVE_PATH := "user://alphabet_flashcards_settings.cfg"
const BGM_STREAM_PATH := "res://assets/audio/sfx/bgm_playroom.ogg"
const BGM_BASE_VOLUME_DB: float = 0.0
const BGM_DUCK_VOLUME_DB: float = -5.5

# Audio & Haptics (toddler-puzzle parity)
var sfx_muted: bool = false
var music_muted: bool = false
var haptics_enabled: bool = true

# Curriculum & Play Options (Ages 2-4)
var shuffled_order: bool = false
var letter_case: String = "both"        # "both" (Aa), "upper" (A), "lower" (a)
var voice_style: String = "classic"     # "classic" (A is for Apple), "phonics" (A says ah! ...), "simple" (Apple!)
var auto_advance: bool = true
var show_word_labels: bool = true
var show_jump_bar: bool = false
var play_mode: String = "explore"       # "explore" or "find_it"

var completed_letters: Dictionary = {}

var bgm_player: AudioStreamPlayer = null
var _bgm_duck_tween: Tween = null


func _ready() -> void:
	# Prevent accidental Android edge-back gestures from exiting mid-play
	get_tree().set_quit_on_go_back(false)
	get_tree().auto_accept_quit = false
	load_settings()
	_apply_audio_settings()
	_setup_bgm()


func _notification(what: int) -> void:
	if what == NOTIFICATION_WM_GO_BACK_REQUEST:
		pass


func _setup_bgm() -> void:
	if DisplayServer.get_name() == "headless":
		return
	if not ResourceLoader.exists(BGM_STREAM_PATH):
		return
	var stream := load(BGM_STREAM_PATH) as AudioStream
	if stream == null:
		return
	bgm_player = AudioStreamPlayer.new()
	bgm_player.name = "BgmPlayer"
	bgm_player.bus = &"Music"
	bgm_player.stream = stream
	bgm_player.volume_db = BGM_BASE_VOLUME_DB
	add_child(bgm_player)
	bgm_player.finished.connect(bgm_player.play)
	bgm_player.play()


func duck_bgm(ducked: bool) -> void:
	if bgm_player == null or not is_instance_valid(bgm_player):
		return
	if _bgm_duck_tween != null and _bgm_duck_tween.is_running():
		_bgm_duck_tween.kill()
	var target_db: float = BGM_DUCK_VOLUME_DB if ducked else BGM_BASE_VOLUME_DB
	_bgm_duck_tween = create_tween()
	_bgm_duck_tween.tween_property(bgm_player, "volume_db", target_db, 0.25).set_trans(Tween.TRANS_SINE)


func set_sfx_muted(muted: bool) -> void:
	sfx_muted = muted
	_apply_audio_settings()
	save_settings()
	settings_changed.emit("sfx_muted")


func set_music_muted(muted: bool) -> void:
	music_muted = muted
	_apply_audio_settings()
	save_settings()
	settings_changed.emit("music_muted")


func set_haptics_enabled(enabled: bool) -> void:
	haptics_enabled = enabled
	save_settings()
	settings_changed.emit("haptics_enabled")


func set_shuffled_order(enabled: bool) -> void:
	shuffled_order = enabled
	save_settings()
	settings_changed.emit("shuffled_order")


func set_letter_case(mode: String) -> void:
	if mode in ["both", "upper", "lower"]:
		letter_case = mode
		save_settings()
		settings_changed.emit("letter_case")


func set_voice_style(style: String) -> void:
	if style in ["classic", "phonics", "simple"]:
		voice_style = style
		save_settings()
		settings_changed.emit("voice_style")


func set_auto_advance(enabled: bool) -> void:
	auto_advance = enabled
	save_settings()
	settings_changed.emit("auto_advance")


func set_show_word_labels(enabled: bool) -> void:
	show_word_labels = enabled
	save_settings()
	settings_changed.emit("show_word_labels")


func set_show_jump_bar(enabled: bool) -> void:
	show_jump_bar = enabled
	save_settings()
	settings_changed.emit("show_jump_bar")


func set_play_mode(mode: String) -> void:
	if mode in ["explore", "find_it"]:
		play_mode = mode
		save_settings()
		settings_changed.emit("play_mode")


func mark_letter_completed(letter: String) -> void:
	if letter.is_empty():
		return
	completed_letters[letter.to_upper()] = true
	save_settings()


func is_letter_completed(letter: String) -> bool:
	return bool(completed_letters.get(letter.to_upper(), false))


func reset_progress() -> void:
	completed_letters.clear()
	save_settings()
	settings_changed.emit("progress_reset")


func trigger_haptic(duration_ms: int = 18) -> void:
	if not haptics_enabled:
		return
	if OS.has_feature("mobile") or OS.has_feature("android") or OS.has_feature("ios"):
		Input.vibrate_handheld(duration_ms)


func _apply_audio_settings() -> void:
	var sfx_bus := AudioServer.get_bus_index("SFX")
	var voice_bus := AudioServer.get_bus_index("Voice")
	var music_bus := AudioServer.get_bus_index("Music")
	if sfx_bus != -1:
		AudioServer.set_bus_mute(sfx_bus, sfx_muted)
	if voice_bus != -1:
		AudioServer.set_bus_mute(voice_bus, sfx_muted)
	if music_bus != -1:
		AudioServer.set_bus_mute(music_bus, music_muted)


func save_settings(path: String = SAVE_PATH) -> int:
	var cfg := ConfigFile.new()
	cfg.set_value("audio", "sfx_muted", sfx_muted)
	cfg.set_value("audio", "music_muted", music_muted)
	cfg.set_value("feedback", "haptics_enabled", haptics_enabled)
	cfg.set_value("learning", "shuffled_order", shuffled_order)
	cfg.set_value("learning", "letter_case", letter_case)
	cfg.set_value("learning", "voice_style", voice_style)
	cfg.set_value("learning", "auto_advance", auto_advance)
	cfg.set_value("learning", "show_word_labels", show_word_labels)
	cfg.set_value("learning", "show_jump_bar", show_jump_bar)
	cfg.set_value("learning", "play_mode", play_mode)
	cfg.set_value("progress", "completed_letters", completed_letters)
	return cfg.save(path)


func load_settings(path: String = SAVE_PATH) -> int:
	var cfg := ConfigFile.new()
	var err := cfg.load(path)
	if err != OK:
		return err
	sfx_muted = bool(cfg.get_value("audio", "sfx_muted", false))
	music_muted = bool(cfg.get_value("audio", "music_muted", false))
	haptics_enabled = bool(cfg.get_value("feedback", "haptics_enabled", true))
	shuffled_order = bool(cfg.get_value("learning", "shuffled_order", false))
	letter_case = str(cfg.get_value("learning", "letter_case", "both"))
	voice_style = str(cfg.get_value("learning", "voice_style", "classic"))
	auto_advance = bool(cfg.get_value("learning", "auto_advance", true))
	show_word_labels = bool(cfg.get_value("learning", "show_word_labels", true))
	show_jump_bar = bool(cfg.get_value("learning", "show_jump_bar", false))
	play_mode = str(cfg.get_value("learning", "play_mode", "explore"))
	var saved_completed = cfg.get_value("progress", "completed_letters", {})
	if saved_completed is Dictionary:
		completed_letters = saved_completed
	return OK
