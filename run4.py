from BaseRobot import *

# Run 4
#
# Missions:        TODO - which mission(s) this run scores
# Starting setup:  TODO - how the robot sits in home, arm position, preloaded pieces
# Anything else:   TODO - alignment notes, what to check before pressing CENTER
def run(br: BaseRobot):
    br.driveBase.use_gyro(True)
    # TODO: write the steps for run 4, e.g.
    # br.driveForDistance(distance=300, speedPct=70)
    # br.turnInPlace(angle=90)
    br.driveBase.straight(-20, Stop.COAST)
    br.driveBase.settings(900, [400, 400], 900, [5000, 3000])
    br.driveBase.straight(670)
    br.driveBase.straight(3,Stop.NONE)
    #while LEFT_COLOR_SENSOR.reflection() < 90 and RIGHT_COLOR_SENSOR.reflection() < 90:
    #    pass
    while LEFT_COLOR_SENSOR.reflection() > 20 and RIGHT_COLOR_SENSOR.reflection() > 20:
        pass
    br.driveBase.turn(angle=-90)
    br.driveBase.straight(280)
    br.driveBase.turn(130)
    br.driveBase.straight(40)
    br.rightAttachmentMotor.run_angle(400,200)
    br.driveBase.straight(46)
    br.rightAttachmentMotor.run_angle(900, -200)
    br.driveBase.straight(-20)
    br.driveBase.turn(-2)
    br.driveBase.settings(500, [75, 75], 700, [5000, 3000])
    br.driveBase.straight(105)
    br.driveBase.settings(900, [400, 400], 900, [5000, 3000])
    br.driveBase.straight(-95)
    br.driveBase.turn(-80)
    br.driveBase.settings(900, [500, 500], 900, [5000, 3000])
    br.leftAttachmentMotor.run_angle(-400, 300)
    br.driveBase.straight(-900)

# Leave everything below here and don't type anything below this line
# If running this program directly (not from the master program), this is
# how we know it is running directly. In which case, this method will
# create a BaseRobot and run the Run(br) method above.
# In other words, keep these three lines at the bottom of your code and
# everything will be fine.
if __name__ == "__main__":
    br = BaseRobot()
    run(br)
