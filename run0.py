from BaseRobot import *

# Run 2
#
# Missions:        TODO - which mission(s) this run scores
# Starting setup:  TODO - how the robot sits in home, arm position, preloaded pieces
# Anything else:   TODO - alignment notes, what to check before pressing CENTER
def run(br: BaseRobot):
  #Rising Roots M0___
  br.driveBase.straight(780)

  #br.rightAttachmentMotor.run_angle(-650, 300) #lift first red of rising roots
  br.rightAttachmentMotor.run_until_stalled(-650) #lift first red of rising roots
  br.driveBase.straight(-20) #robot moves forward to be underneath red
  br.rightAttachmentMotor.run_until_stalled(650) #come back down
  br.driveBase.straight(40) #go forward to go below second red 
  #br.rightAttachmentMotor.run_angle(-600, 300) #lift second red
  br.rightAttachmentMotor.run_until_stalled(-600) #lift second red\


  #Lucky Leaves
  br.driveBase.straight(-50) #moving backwards, away from rising roots
  br.leftAttachmentMotor.run_until_stalled(-200)#attachment comes down
  br.driveBase.turn(-20) #turning towards lucky leaves
  wait(250)
  br.driveBase.straight(68)#robot goes straight to go inside the loops
  br.leftAttachmentMotor.run_angle(200, 150)#attachment comes up to 
  br.driveBase.settings(straight_speed=900, straight_acceleration=600, turn_rate=150, turn_acceleration=150) #driveBase settings
  br.driveBase.arc(-500, -120) #robot comes back to home
