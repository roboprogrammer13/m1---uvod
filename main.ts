//  Zatřesení
input.onGesture(Gesture.Shake, function on_gesture_shake() {
    basic.showIcon(IconNames.Surprised)
    music.play(music.builtInPlayableMelody(Melodies.Wawawawaa), music.PlaybackMode.UntilDone)
})
//  Tlačítko A: nízký tón
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    basic.showString("A zmáčknuto")
    music.playTone(282, music.beat(BeatFraction.Half))
})
//  Dotyk loga, jen V2
input.onLogoEvent(TouchButtonEvent.Pressed, function on_logo_pressed() {
    basic.showIcon(IconNames.Heart)
    music.play(music.builtInPlayableMelody(Melodies.JumpUp), music.PlaybackMode.UntilDone)
})
//  Vzhůru nohama: smutná melodie
input.onGesture(Gesture.LogoDown, function on_gesture_logo_down() {
    basic.showIcon(IconNames.Sad)
    music.play(music.builtInPlayableMelody(Melodies.Funeral), music.PlaybackMode.UntilDone)
})
//  A+B zároveň: melodie
input.onButtonPressed(Button.AB, function on_button_pressed_ab() {
    basic.showIcon(IconNames.EighthNote)
    music.play(music.builtInPlayableMelody(Melodies.Dadadadum), music.PlaybackMode.UntilDone)
})
//  Tlačítko B: vysoký tón
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    basic.showString("B")
    music.playTone(523, music.beat(BeatFraction.Half))
})
//  Start: uvítací melodie
basic.showIcon(IconNames.Happy)
music.play(music.builtInPlayableMelody(Melodies.PowerUp), music.PlaybackMode.UntilDone)
