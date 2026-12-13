from BaseRobot import *
from pybricks.tools import StopWatch, wait

# Add good comments, such as what the mission is supposed to do,
# how to align the robot in home, any initial starting instructions,
# such as how it should be loaded with anything, arm positions, etc.
 
# When we run this program from the master program, we will call this
# "Run(br)" method.
def run(br : BaseRobot):
    br.driveBase.settings(900, [400, 400], 900, [5000, 3000])

    br.driveBase.reset()

    br.leftAttachmentMotor.run_until_stalled(670, Stop.BRAKE, 40)
    br.rightAttachmentMotor.run_until_stalled(670, Stop.COAST, 40)
    br.driveBase.straight(-20, Stop.COAST)
    br.driveBase.use_gyro(True)


    # head to the dropbox
    br.driveBase.straight(690)
    br.driveBase.turn(45)
    br.driveBase.straight(200)

    # push it down 
    br.leftAttachmentMotor.run_angle(-400, 250)
    br.leftAttachmentMotor.run_angle(400, 250)

    #move back
    br.driveBase.straight(-70)
    br.driveBase.turn(30)

    #old tree 
    br.driveBase.straight(30)
    br.rightAttachmentMotor.run_angle(-400, 200)
    br.rightAttachmentMotor.run_angle(400, 200)

    # go back home 
    br.driveBase.straight(-140)
    br.driveBase.turn(90)
    br.driveBase.straight(600)

# Leave everything below here and don't type anything below this line
# If running this program directly (not from the master program), this is
# how we know it is running directly. In which case, this method will
# create a BaseRobot and run the Run(br) method above.
# In other words, keep these three lines at the bottom of your code and
# everything will be fine.
if __name__ == "__main__":
    br = BaseRobot()
    run(br)
