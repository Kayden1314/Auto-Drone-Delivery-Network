import asyncio
import math

from mavsdk.asyncio import Mavsdk, Configuration, ComponentType
from mavsdk.asyncio.plugins.action import ActionAsync
from mavsdk.asyncio.plugins.telemetry import TelemetryAsync
from mavsdk.asyncio.plugins.offboard import OffboardAsync, PositionNedYaw


# Wait until the drone reaches the target position
async def wait_for_position(telemetry, north, east, down):

    async for data in telemetry.subscribe_position_velocity_ned():

        position = data.position

        distance = math.sqrt(
            (position.north_m - north) ** 2
            + (position.east_m - east) ** 2
            + (position.down_m - down) ** 2
        )

        if distance < 0.5:
            print("Target position reached!")
            break


async def main():

    # Establish MAVSDK connection
    configuration = Configuration.create_with_component_type(
        ComponentType.GROUND_STATION
    )

    mavsdk = Mavsdk(configuration)

    await mavsdk.add_any_connection("udpin://127.0.0.1:14540")

    print("Waiting for drone connection...")
    drone = await mavsdk.first_autopilot(10.0)

    action = ActionAsync(drone)
    telemetry = TelemetryAsync(drone)
    offboard = OffboardAsync(drone)

    # Wait for drone readiness
    print("Waiting for drone to be ready...")

    async for health in telemetry.subscribe_health():
        if (health.is_global_position_ok
                and health.is_home_position_ok
                and health.is_local_position_ok):
            break

    # Record starting position
    async for data in telemetry.subscribe_position_velocity_ned():
        start_north = data.position.north_m
        start_east = data.position.east_m
        start_down = data.position.down_m
        break

    target_down = start_down - 5.0

    print("Starting position:",
          start_north, start_east, start_down)

    await action.set_takeoff_altitude(5.0)
    print("Arming motors...")
    await action.arm()

    try:
        print("Taking off...")
        await action.takeoff()

        await asyncio.wait_for(
            wait_for_position(
                telemetry, start_north, start_east, target_down
            ),
            timeout=30
        )

        # Initialize Offboard setpoint
        await offboard.set_position_ned(
            PositionNedYaw(
                start_north, start_east, target_down, 0.0
            )
        )

        await asyncio.sleep(2)

        print("Starting Offboard mode...")
        await offboard.start()

        # Move 10 meters north
        print("Moving 10 meters north...")

        await offboard.set_position_ned(
            PositionNedYaw(
                start_north + 10.0, start_east, target_down, 0.0
            )
        )

        await asyncio.wait_for(
            wait_for_position(
                telemetry, start_north + 10.0,
                start_east, target_down
            ),
            timeout=30
        )

        print("Hovering for 5 seconds...")
        await asyncio.sleep(5)

        # Return to starting position
        print("Returning to starting position...")

        await offboard.set_position_ned(
            PositionNedYaw(
                start_north, start_east, target_down, 0.0
            )
        )

        await asyncio.wait_for(
            wait_for_position(
                telemetry, start_north, start_east, target_down
            ),
            timeout=30
        )

        print("Stopping Offboard mode...")
        await offboard.stop()

    finally:
        print("Landing...")
        await action.land()

    async for in_air in telemetry.subscribe_in_air():
        if not in_air:
            print("Landing successful!")
            break

    print("Navigation test completed!")


if __name__ == "__main__":
    asyncio.run(main())