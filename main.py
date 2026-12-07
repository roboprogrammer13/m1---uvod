# Zatřesení

def on_gesture_shake():
    basic.show_icon(IconNames.SURPRISED)
    music.play(music.built_in_playable_melody(Melodies.WAWAWAWAA),
        music.PlaybackMode.UNTIL_DONE)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

# Tlačítko A: nízký tón

def on_button_pressed_a():
    basic.show_string("A zmáčknuto")
    music.play_tone(282, music.beat(BeatFraction.HALF))
input.on_button_pressed(Button.A, on_button_pressed_a)

# Dotyk loga, jen V2

def on_logo_pressed():
    basic.show_icon(IconNames.HEART)
    music.play(music.built_in_playable_melody(Melodies.JUMP_UP),
        music.PlaybackMode.UNTIL_DONE)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

# Vzhůru nohama: smutná melodie

def on_gesture_logo_down():
    basic.show_icon(IconNames.SAD)
    music.play(music.built_in_playable_melody(Melodies.FUNERAL),
        music.PlaybackMode.UNTIL_DONE)
input.on_gesture(Gesture.LOGO_DOWN, on_gesture_logo_down)

# A+B zároveň: melodie

def on_button_pressed_ab():
    basic.show_icon(IconNames.EIGHTH_NOTE)
    music.play(music.built_in_playable_melody(Melodies.DADADADUM),
        music.PlaybackMode.UNTIL_DONE)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

# Tlačítko B: vysoký tón

def on_button_pressed_b():
    basic.show_string("B")
    music.play_tone(523, music.beat(BeatFraction.HALF))
input.on_button_pressed(Button.B, on_button_pressed_b)

# Start: uvítací melodie
basic.show_icon(IconNames.HAPPY)
music.play(music.built_in_playable_melody(Melodies.POWER_UP),
    music.PlaybackMode.UNTIL_DONE)