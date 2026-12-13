from BaseRobot import *

# Run 4
#
# Missions:        TODO - which mission(s) this run scores
# Starting setup:  TODO - how the robot sits in home, arm position, preloaded pieces
# Anything else:   TODO - alignment notes, what to check before pressing CENTER
def run(br: BaseRobot):
    # TODO: write the steps for run 4, e.g.
    # br.driveForDistance(distance=300, speedPct=70)
    # br.turnInPlace(angle=90)

    #print("Battery:", max(0, min(100, round((hub.battery.voltage() - 6000) / 23))), "%") #Checks the battery of robot 

    #print("Battery:", max(0, min(100, round((hub.battery.voltage() - 6000) / 23))), "%") #Checks the battery of robot 

    # stopWatch = StopWatch() 
    # DriveBase
    #driveBase = DriveBase(leftDriveMotor, rightDriveMotor, 56, 80)
    br.driveBase.use_gyro(True)
    br.driveBase.settings(straight_speed=900, straight_acceleration=400, turn_rate=400, turn_acceleration=200) #States my speed of our robot
    #Straight speed=150

    br.driveBase.straight(920)#changed from 900
    br.driveBase.turn(-90) #Drone survey done
    wait(100) #Wait so the robot doesn't make an error 
    br.driveBase.turn(90) #Turns the robot back the same amount 

    br.driveBase.straight(-160) 

    br.driveBase.turn(-90)
    #Turn completed and going forward for biocentric
    br.driveBase.use_gyro(False)
    br.driveBase.straight(-150) #added this to square against the wall
    wait(400) #Wait for accuracy

    br.driveBase.use_gyro(True)
    br.driveBase.straight(530) #was 540 snd getting stuck on the model was 470 before squaring against wall

    br.driveBase.turn(95)
    br.driveBase.straight(70, wait=False) #Garden Skylight completely pushed in 

    br.rightAttachmentMotor.run_angle(400, 325)#Runs until stall (gear click) based on direction if speed if positive or negative
    br.driveBase.straight(-10)
    br.driveBase.turn(-30)
    br.rightAttachmentMotor.run_angle(800,80) #Finished Compost Hatch

    br.rightAttachmentMotor.run_angle(150,-180)#Finished Nesting Canopy
    wait(1000)
    br.rightAttachmentMotor.run_angle(100,100) #Completed Biocientric Architechiture, goes down
    br.driveBase.turn(20)
    br.driveBase.straight(-85)
    br.rightAttachmentMotor.run_angle(200,-150) #Lifts rightAttachment back 
    br.driveBase.turn(85)
    br.driveBase.straight(170)
    br.driveBase.turn(-85)
    br.driveBase.arc(1300,55) #The robot was hitting other missions, therefore we made it curve


# Leave everything below here and don't type anything below this line
# If running this program directly (not from the master program), this is
# how we know it is running directly. In which case, this method will
# create a BaseRobot and run the Run(br) method above.
# In other words, keep these three lines at the bottom of your code and
# everything will be fine.
if __name__ == "__main__":
    br = BaseRobot()
    run(br) 


