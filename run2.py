from BaseRobot import *

# Run 2
#
# Missions:        TODO - which mission(s) this run scores
# Starting setup:  TODO - how the robot sits in home, arm position, preloaded pieces
# Anything else:   TODO - alignment notes, what to check before pressing CENTER
def run(br: BaseRobot):
    # print("Battery:", max(0, min(100, round((hub.battery.voltage() - 6000) / 23))), "%")
    # DriveBase
    # br.driveBase = DriveBase(leftDriveMotor, rightDriveMotor, 56, 80)
    br.driveBase.settings(600, [125, 125], 700, [350, 450])
    br.driveBase.use_gyro(True)
    br.driveBase.reset()
    br.driveBase.settings(straight_speed=950, straight_acceleration=950, turn_rate=200, turn_acceleration=200)


    #Exploding Seeds
    br.rightAttachmentMotor.run_angle(550,-300)
    br.leftAttachmentMotor.run_until_stalled(-500, Stop.BRAKE, 20)
    br.driveBase.straight(380) #straight so that robot will be in line with exploding seeds
    br.driveBase.turn(-45) #turn to face exploding seeds
    br.driveBase.straight(60) #get close to mission
    #Lifts arm to pick up seed and move back, then throwing seed into home
    br.leftAttachmentMotor.run_angle(550,38)
    br.driveBase.straight(45)
    br.leftAttachmentMotor.run_angle(550,65)
    br.driveBase.straight(-15)
    br.leftAttachmentMotor.run_angle(550,28)
    br.driveBase.straight(-65)
    br.leftAttachmentMotor.run_angle(550,400)


    #Tree
    br.driveBase.settings(straight_speed=300, straight_acceleration=950, turn_rate=200, turn_acceleration=200)
    br.driveBase.turn(-47.5)
    br.driveBase.reset()
    wait(100)
    br.driveBase.straight(340)
    br.driveBase.turn(47.5)
    br.driveBase.reset
    br.driveBase.straight(145)
    br.rightAttachmentMotor.run_until_stalled(500, Stop.BRAKE, 30)
    br.leftAttachmentMotor.run_angle(550,-120)
    br.driveBase.turn(-44, Stop.BRAKE)
    wait(100)

    br.driveBase.settings(straight_speed=100, straight_acceleration=950, turn_rate=200, turn_acceleration=200)
    #rightAttachmentMotor.run_angle(550,-300, wait=False)



    br.driveBase.straight(100)
    br.rightAttachmentMotor.run_angle(550,-170)
    wait(500)
    br.rightAttachmentMotor.run_angle(550,170) 
    br.driveBase.straight(-155)
    #120
    #wait(100)


    #rightAttachmentMotor.run_angle(-200,-50)
    #driveBase.straight(-20)
    #rightAttachmentMotor.run_angle(-200,-50)
    #driveBase.straight(325)
    '''
    print(leftColorSensor.reflection())
    print(rightColorSensor.reflection())
    print("Sensing Color")
    '''
    '''
    driveBase.drive(90, 0)
    while rightColorSensor.reflection() < 90:
    #    print(rightColorSensor.reflection())
    driveBase.hold()
    '''

    br.rightAttachmentMotor.run_angle(550,-300)


    br.driveBase.straight(15,Stop.NONE)
    #wait(2500)
    
    while br.rightColorSensor.reflection() < 95: pass
    #print("color sensing")
    #while rightColorSensor.reflection() > 15: pass
    print("color sensed")
    br.driveBase.brake()
    #print(rightColorSensor.reflection())
    

    #wait(500)
    br.driveBase.straight(50)
    #driveBase.straight(-10)


    '''
    driveBase.drive(90, 0)
    while rightColorSensor.reflection() > 17:
        print(rightColorSensor.reflection())
    driveBase.hold()
    print("sensed Color")
    '''
    '''
    driveBase.straight(1,Stop.NONE)
    while rightColorSensor.reflection() > 15: pass
        #print(rightColorSensor.reflection())
    driveBase.brake()
    print("sensed Color")
    '''
    '''
    driveBase.drive(100,0)
    while leftColorSensor.reflection() < 90 and rightColorSensor.reflection() < 90:
        pass
    driveBase.stop()
    '''
    br.driveBase.settings(straight_speed=950, straight_acceleration=950, turn_rate=200, turn_acceleration=200)

    wait(500)

    # start vine
    '''
    driveBase.straight(-230)
    rightAttachmentMotor.run_angle(550, 310)
    wait(100)
    driveBase.straight(140)



    rightAttachmentMotor.run_angle(550,-135)
    driveBase.straight(-20)
    rightAttachmentMotor.run_angle(550, 135)

    driveBase.straight(30)

    driveBase.turn(30)



    rightAttachmentMotor.run_angle(550, -5)
    '''
    #driveBase.straight(-40)
    #driveBase.turn(20)
    br.rightAttachmentMotor.run_angle(550, -300, wait=False)
    br.driveBase.brake()
    br.driveBase.settings(straight_speed=100, straight_acceleration=100, turn_rate=200, turn_acceleration=200)
    br.driveBase.straight(-100)
    br.driveBase.settings(straight_speed=950, straight_acceleration=950, turn_rate=200, turn_acceleration=200)
    br.driveBase.turn(20) 
    #br.driveBase.straight(-270)
    br.driveBase.arc(-500, -50, None, Stop.NONE)
    br.driveBase.straight(-160)
    '''
    leftColorSensor.detectable_colors([Color.WHITE,Color.BLACK,Color.NONE, Color.GREEN, Color.ORANGE])
    rightColorSensor.detectable_colors([Color.BLACK, Color.WHITE,Color.NONE, Color.GREEN, Color. ORANGE])
    driveBase.straight(200,Stop.NONE)
    while not leftColorSensor.reflection < 25 and rightColorSensor.reflection < 25:
        pass
    driveBase.straight(0)
    wait(1000)
    driveBase.straight(200,Stop.NONE)
    while not leftColorSensor.reflection > 90 and rightColorSensor.reflection > 90:
        pass
    driveBase.straight(0)
    #driveBase.straight(200)

    '''
    '''
    rightAttachmentMotor.run_angle(550,-320,wait=False)
    driveBase.straight(-130)
    driveBase.turn(35)
    driveBase.straight(-770)
    driveBase.brake()
    '''
    #color sensor code ⬇️
    '''
    leftColorSensor.detectable_colors(BLACK,WHITE,NONE)
    rightColorSensor.detectable_colors(BLACK,WHITE,NONE)
    driveBase.drive(300)
    while not leftColorSensor.color(BLACK) and rightColorSensor.color(BLACK):
        pass
    driveBase.stop()
    '''

    pass


# Leave everything below here and don't type anything below this line
# If running this program directly (not from the master program), this is
# how we know it is running directly. In which case, this method will
# create a BaseRobot and run the Run(br) method above.
# In other words, keep these three lines at the bottom of your code and
# everything will be fine.
if __name__ == "__main__":
    br = BaseRobot()
    run(br)
# TO RUN CODE





