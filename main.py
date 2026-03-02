nezhaV2.combo_stop()
nezhaV2.set_combo_motor(nezhaV2.MotorPostion.M1, nezhaV2.MotorPostion.M2)

def on_forever():
    basic.show_icon(IconNames.SMALL_DIAMOND)
    basic.pause(1000)
    basic.show_icon(IconNames.DIAMOND)
    nezhaV2.move(nezhaV2.MotorPostion.M1,
        10,
        nezhaV2.MovementDirection.CCW,
        90,
        nezhaV2.SportsMode.DEGREE)
    basic.pause(1000)
    nezhaV2.move(nezhaV2.MotorPostion.M2,
        20,
        nezhaV2.MovementDirection.CW,
        90,
        nezhaV2.SportsMode.DEGREE)
    basic.pause(1000)
    nezhaV2.combo_move(30,
        nezhaV2.VerticallDirection.UP,
        90,
        nezhaV2.DistanceAndAngleUnit.DEGREE)
basic.forever(on_forever)
