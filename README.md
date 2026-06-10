# ROS 2 Humble Study 🤖

ROS 2 Humble를 학습하기 위한 프로젝트입니다. 
**Turtlesim을 활용한 Publisher/Subscriber, Service Server, Action Server 학습**

**환경: Ubuntu 22.04 LTS + ROS 2 Humble**

## 🚀 빌드 및 실행

### 📝 package.xml 설정 (my_first_package)

필수 의존성 추가 이유:

```xml
<depend>rclpy</depend>           <!-- ROS 2 Python API: 노드 생성, 통신 기능 -->
<depend>std_msgs</depend>        <!-- 표준 메시지 타입 사용 -->
<depend>geometry_msgs</depend>   <!-- 기하학 메시지 (속도, 위치) -->
<depend>turtlesim</depend>       <!-- Turtle Simulator: 시각적 학습 -->
<depend>my_first_package_msgs</depend>  <!-- 커스텀 메시지 사용 -->
```

### 📝 setup.py 설정 이유

```python
# console_scripts: 터미널에서 직접 실행 가능한 명령어 등록
entry_points={
    'console_scripts': [
        'my_first_node = my_first_package.my_first_node:main',
        'my_publisher = my_first_package.my_publisher:main',
        'my_subscriber = my_first_package.my_subscriber:main',
        'my_service_server = my_first_package.my_service_server:main',
        'turtle_cmd_vel = my_first_package.turtle_cmd_and_pose:main',
        'dist_turtle_action_server = my_first_package.dist_turtle_action_server:main',
        'my_multi_thread = my_first_package.my_multi_thread:main',
    ],
}
```

**왜 필요한가?**
- `ros2 run my_first_package my_publisher` 같은 명령어를 실행 가능하게 함
- 없으면 직접 Python 파일을 실행해야 함

### 📝 package.xml 설정 (my_first_package_msgs)

```xml
<buildtool_depend>ament_cmake</buildtool_depend>        <!-- CMake 빌드 도구 -->
<build_depend>rosidl_default_generators</build_depend>  <!-- 메시지/서비스 생성 -->
<exec_depend>rosidl_default_runtime</exec_depend>       <!-- 메시지/서비스 실행 -->
<member_of_group>rosidl_interface_packages</member_of_group>  <!-- 인터페이스 패키지 지정 -->
```

**왜 필요한가?**
- `CmdAndPoseVel.msg`, `MultiSpawn.srv`, `DistTurtle.action`을 빌드하고 실행하기 위해

### 패키지 생성 명령어
```bash
# Python 패키지
ros2 pkg create --build-type ament_python my_first_package

# CMake 메시지/서비스 패키지
ros2 pkg create --build-type ament_cmake my_first_package_msgs
```

### 환경 설정 (bashrc)
```bash
# ~/.bashrc에 추가
alias humble="source /opt/ros/humble/setup.bash; echo \"Ros humble is Activated!\""
alias ros2study="humble; source ~/ros2_study/install/local_setup.bash; echo \"Ros2_study is Activated!\""
```

### 빌드
```bash
cd Ros2_humble_study-main
humble
colcon build
source install/setup.bash
```

## 🎮 실행 방법

### 📌 멀티스레드 (동시 처리)
```bash
# 터미널 1 - Turtlesim 시작
ros2 run turtlesim turtlesim_node

# 터미널 2 - 멀티스레드 노드 실행
ros2 run my_first_package my_multi_thread

# 터미널 3 - Turtle 속도 제어
ros2 run turtlesim turtle_teleop_key
```

## 🔍 노드 및 토픽 확인
```bash
# 실행 중인 모든 노드 확인
ros2 node list

# 발행/구독되는 토픽 확인
ros2 topic list

# 특정 토픽 메시지 보기
ros2 topic echo /cmd_and_pose_vel

# 서비스 목록
ros2 service list

# 액션 목록
ros2 action list
```

## 📦 커스텀 메시지/서비스/액션 (my_first_package_msgs)

**Turtlesim 시뮬레이터와 함께 사용하여 ROS 2의 통신 패턴을 학습합니다.**

### 1️⃣ Message: CmdAndPoseVel.msg
```
float32 cmd_vel_linear      # 선속도 명령값
float32 cmd_vel_angular     # 각속도 명령값
float32 pose_x              # 로봇 X 위치
float32 pose_y              # 로봇 Y 위치
float32 linear_vel          # 현재 선속도
float32 angular_vel         # 현재 각속도
```

**Turtlesim 활용:** 거북이의 명령과 자세 정보를 함께 전달

**📌 사용 예시:**
```bash
# 터미널 1 - Turtlesim 시작
ros2 run turtlesim turtlesim_node

# 터미널 2 - Publisher (메시지 발행)
ros2 run my_first_package my_publisher

# 터미널 3 - Subscriber (메시지 구독)
ros2 run my_first_package my_subscriber

# 터미널 4 - 토픽 확인
ros2 topic echo /cmd_and_pose_vel
```

---

### 2️⃣ Service: MultiSpawn.srv 

```
# Request
int64 num           # 스폰할 로봇 개수
---
# Response
float64[] x         # 각 로봇의 X 좌표
float64[] y         # 각 로봇의 Y 좌표
float64[] theta     # 각 로봇의 각도
```

**Turtlesim 활용:** 여러 거북이를 동시에 생성

![DistTurtle Action](picture/Multi.png)

**📌 사용 예시:**
```bash
# 터미널 1 - Turtlesim 시작
ros2 run turtlesim turtlesim_node

# 터미널 2 - Service Server 실행
ros2 run my_first_package my_service_server

# 터미널 3 - Service 호출 (3마리 거북이 생성)
ros2 service call /multi_spawn my_first_package_msgs/srv/MultiSpawn "{num: 3}"
```

---

### 3️⃣ Action: DistTurtle.action
```
# Goal (요청)
float32 linear_x    # 선속도
float32 angular_z   # 각속도
float32 dist        # 목표 거리
---
# Result (최종 결과)
float32 pos_x       # 최종 X 위치
float32 pos_y       # 최종 Y 위치
float32 pos_theta   # 최종 각도
float32 result_dist # 실제 이동 거리
---
# Feedback (진행 상황)
float32 remained_dist  # 남은 거리
```

**Turtlesim 활용:** 거북이가 지정된 거리를 이동하는 동안 실시간 진행 상황 전달

![DistTurtle Action](picture/Action.png)

**📌 사용 예시:**
```bash
# 터미널 1 - Turtlesim 시작
ros2 run turtlesim turtlesim_node

# 터미널 2 - Action Server 실행
ros2 run my_first_package dist_turtle_action_server

# 터미널 3 - Action 요청 (거리 2.0m 이동)
ros2 action send_goal /dist_turtle my_first_package_msgs/action/DistTurtle "{linear_x: 0.5, angular_z: 0.0, dist: 2.0}"
```

## 📚 참고

- [ROS 2 Humble 공식 문서](https://docs.ros.org/en/humble/)

## 📄 라이선스

MIT License
