from launch import LaunchDescription
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    description = FindPackageShare('stingray_description')
    bringup = FindPackageShare('stingray_bringup')

    urdf = PathJoinSubstitution(
        [
            description,
            'urdf',
            'stingray.urdf.xacro',
        ]
    )

    controllers = PathJoinSubstitution(
        [
            bringup,
            'config',
            'controllers.yaml',
        ]
    )

    robot_description = ParameterValue(
        Command(['xacro ', urdf]),
        value_type=str,
    )

    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}],
        output='screen',
    )

    controller_manager = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[controllers],
        output='screen',
    )

    joint_state_broadcaster = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen',
    )

    thruster_controller = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            'thruster_controller',
            '--param-file',
            controllers,
        ],
        output='screen',
    )

    return LaunchDescription(
        [
            robot_state_publisher,
            controller_manager,
            joint_state_broadcaster,
            thruster_controller,
        ]
    )
