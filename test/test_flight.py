# Documentation: https://mavsdk.mavlink.io/main/en/python/quickstart.html

import asyncio
from mavsdk.asyncio import Mavsdk, Configuration, ComponentType
from mavsdk.asyncio.plugins.action import ActionAsync
from mavsdk.asyncio.plugins.telemetry import TelemetryAsync


async def main():

    # 1. Establish connection
    configuration = Configuration.create_with_component_type(
        ComponentType.GROUND_STATION
    )

    mavsdk = Mavsdk(configuration)

    await mavsdk.add_any_connection("udpin://127.0.0.1:14540")

    print("Waiting for drone connection...")

    drone = await mavsdk.first_autopilot(10.0)

    if drone is None:
        print("No drone found")
        return

    print("Drone connected successfully!")

    action = ActionAsync(drone)
    telemetry = TelemetryAsync(drone)

    # 2. Check flight readiness
    print("Waiting for drone to be ready...")

    async for health in telemetry.subscribe_health():
        if (health.is_global_position_ok
                and health.is_home_position_ok
                and health.is_armable):
            print("Drone is ready!")
            break

    # 3. Set takeoff altitude
    await action.set_takeoff_altitude(5.0)

    # 4. Arm the drone
    print("Arming motors...")
    await action.arm()

    # 5. Take off
    print("Taking off...")
    await action.takeoff()

    # 6. Wait until target altitude is reached
    async for position in telemetry.subscribe_position():
        if position.relative_altitude_m >= 4.8:
            break

    # 7. Hover
    print("Hovering for 10 seconds...")
    await asyncio.sleep(10)

    # 8. Land
    print("Landing...")
    await action.land()

    # 9. Verify landing
    async for in_air in telemetry.subscribe_in_air():
        if not in_air:
            print("Landing successful!")
            break

    print("Flight test completed!")


if __name__ == "__main__":
    asyncio.run(main())