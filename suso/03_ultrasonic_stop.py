# file name: 03_ultrasonic_stop.py
# [2교시] 전후방 초음파 센서 스마트 긴급 제동 (AEB)
# 전진하다 앞에 장애물이 있으면 멈추고 후진, 후진하다 뒤에 장애물이 있으면 멈추고 다시 전진합니다.

from time import sleep, time
from gpiozero import DistanceSensor, LED, TonalBuzzer
from config import PIN, MAX_DISTANCE
import motor_module as rover

# ==========================================================
# [학생 수정 구역] 주행 속도와 제동 거리를 입력하세요!
# ==========================================================
DRIVE_SPEED = 0.4           # 평상시 주행 속도 (0.0 ~ 1.0)
FRONT_STOP_DISTANCE = 0.15  # 전진 중 앞 장애물 몇 m에서 멈출지 (단위: m, 0.15 = 15cm)
REAR_STOP_DISTANCE = 0.15   # 후진 중 뒤 장애물 몇 m에서 멈출지 (단위: m, 0.15 = 15cm)
# ==========================================================

BEEP_TIME = 0.3             # 정지 순간 경고음 길이 (초)
PAUSE_TIME = 1.0            # 멈춘 뒤 방향을 바꾸기 전 잠깐 쉬는 시간 (초)

front_sensor = DistanceSensor(echo=PIN['front_echo'], trigger=PIN['front_trigger'],
                              max_distance=MAX_DISTANCE)
rear_sensor = DistanceSensor(echo=PIN['rear_echo'], trigger=PIN['rear_trigger'],
                             max_distance=MAX_DISTANCE)
led1 = LED(PIN['led1'])
bz = TonalBuzzer(PIN['buzzer'])

# 긴급 정지 : 멈추고, LED 켜고, '삑' 경고음 후 잠깐 대기
def emergency_stop(note):
    rover.move_stop()
    led1.on()
    bz.play(note)
    sleep(BEEP_TIME)
    bz.stop()
    sleep(PAUSE_TIME)
    led1.off()

def main():
    print('Press Ctrl+C to stop')
    print('-'*30)

    direction = 'forward'   # 지금 가는 방향 ('forward' 또는 'backward')

    while True:
        front = front_sensor.distance   # 전방 거리 (단위: m)
        rear = rear_sensor.distance     # 후방 거리 (단위: m)

        if direction == 'forward':
            if front <= FRONT_STOP_DISTANCE:
                # 전방 장애물 감지 -> 긴급 정지 후 후진으로 방향 전환
                print(f'\n[전방 감지] 전방 {front:.2f} m -> 긴급 정지! 후진합니다.')
                emergency_stop('A4')
                direction = 'backward'
            else:
                rover.move_forward(DRIVE_SPEED)
                print(f'전진 중  | 전방: {front:.2f} m  후방: {rear:.2f} m   ', end='\r')

        else:   # direction == 'backward'
            if rear <= REAR_STOP_DISTANCE:
                # 후방 장애물 감지 -> 긴급 정지 후 전진으로 방향 전환
                print(f'\n[후방 감지] 후방 {rear:.2f} m -> 긴급 정지! 전진합니다.')
                emergency_stop('E4')
                direction = 'forward'
            else:
                rover.move_backward(DRIVE_SPEED)
                print(f'후진 중  | 전방: {front:.2f} m  후방: {rear:.2f} m   ', end='\r')

        sleep(0.05)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nStopped. ctrl+c pressed.')
    except Exception as err:
        print(f'\nError : {err}')
    finally:
        rover.cleanup_motor()
        led1.off()
        bz.stop()
        front_sensor.close()
        rear_sensor.close()
        print('Resources released safely.')
