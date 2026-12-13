from BaseRobot import *

# Run 1
#
# Missions:        TODO - which mission(s) this run scores
# Starting setup:  TODO - how the robot sits in home, arm position, preloaded pieces
# Anything else:   TODO - alignment notes, what to check before pressing CENTER
def run(br: BaseRobot):
    br.driveBase.straight(-100) #squaring aganist the wall
    #M03
    br.driveBase.straight(470) #goes straight to knock to flag for flip the rock
    br.driveBase.straight(-500) #comes backwards to deattach from the attachment
