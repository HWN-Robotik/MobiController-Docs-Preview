---
layout: default

title: ROS2-Schnittstellen
parent: Mobi – real
nav_order: 2
---

# ROS2-Schnittstellen
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

{: .warning}
Für MicroROS muss *Fast DDS* verwendet werden. Mehr dazu [hier](https://github.com/micro-ROS/micro_ros_arduino/issues/956){:target="_blank" rel="noopener noreferrer"} und [hier](https://fast-dds.docs.eprosima.com/en/latest/fastdds/ros2/ros2.html){:target="_blank" rel="noopener noreferrer"}. Dies ist auf dem Mobi Image bereits eingerichtet.

## Überblick

Die Firmware stellt ROS2-Topics und Services bereit.

Einige Services und Topics verwenden eigene Nachrichtentypen aus den [Mobi-Schnittstellen]({{ '/ros2/mobi_interfaces.html' | relative_url }}).

## Veröffentlichte Topics

### /battery_state

[sensor_msgs/msg/BatteryState](https://docs.ros2.org/latest/api/sensor_msgs/msg/BatteryState.html){:target="_blank" rel="noopener noreferrer"}

### /button
[std_msgs/msg/Bool](https://docs.ros2.org/latest/api/std_msgs/msg/Bool.html){:target="_blank" rel="noopener noreferrer"}

### /encoders
[mobi_interfaces/msg/EncodersStamped]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacesmsgencodersstamped)

Mehr Informationen zu den Encodern sind in der [Mobi Hardware]({{ '/mobi_hardware/Motor_Encoder.html' | relative_url }}) zu finden.

### /imu
[sensor_msgs/msg/Imu](https://docs.ros2.org/latest/api/sensor_msgs/msg/Imu.html){:target="_blank" rel="noopener noreferrer"}

### /pozyx
[geometry_msgs/msg/PoseStamped](https://docs.ros2.org/latest/api/geometry_msgs/msg/PoseStamped.html){:target="_blank" rel="noopener noreferrer"}

### /temperature
[sensor_msgs/msg/Temperature](https://docs.ros2.org/latest/api/sensor_msgs/msg/Temperature.html){:target="_blank" rel="noopener noreferrer"}

Die Temperatur ist in `°C`.

### /ultra_ranges
[mobi_interfaces/msg/UltraRanges]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacesmsgultraranges)

Die Entfernung ist in `m`.

## Abonnierte Topics

### /cmd_vel
[geometry_msgs/msg/Twist](https://docs.ros2.org/latest/api/geometry_msgs/msg/Twist.html){:target="_blank" rel="noopener noreferrer"}

Die Einheiten sind `mm/s` und `mrad/s`.

## Services

### /boot_bootloader
[std_srvs/srv/Trigger](https://docs.ros2.org/latest/api/std_srvs/srv/Trigger.html){:target="_blank" rel="noopener noreferrer"}

### /imu_get_calib_data
[mobi_interfaces/srv/GetImuCalibData]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvgetimucalibdata)

### /imu_get_calib_status
[mobi_interfaces/srv/GetCalibStatus]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvgetcalibstatus)

### /imu_set_calib_data
[mobi_interfaces/srv/SetImuCalibData]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvsetimucalibdata)

### /led_strip_set
[mobi_interfaces/srv/SetLedStrip]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvsetledstrip)

### /pozyx_get_calib_status
[mobi_interfaces/srv/GetCalibStatus]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvgetcalibstatus)

### /pozyx_get_info
[mobi_interfaces/srv/GetPozyxInfo]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvgetpozyxinfo)

### /pozyx_set_power
[mobi_interfaces/srv/SetPower]({{ '/ros2/mobi_interfaces.html' | relative_url }}#mobi_interfacessrvsetpower)
