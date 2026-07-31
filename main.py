import asyncio
import os

from dotenv import load_dotenv
from viam.components.arm import Arm
from viam.components.camera import Camera
from viam.components.gripper import Gripper
from viam.robot.client import RobotClient

load_dotenv()


async def connect() -> RobotClient:
    api_key = os.environ["VIAM_API_KEY"]
    api_key_id = os.environ["VIAM_API_KEY_ID"]
    address = os.environ["VIAM_ADDRESS"]

    opts = RobotClient.Options.with_api_key(
        api_key=api_key,
        api_key_id=api_key_id,
    )
    return await RobotClient.at_address(address, opts)


async def main() -> None:
    async with await connect() as machine:
        print("Resources:")
        print(machine.resource_names)

        # camera-1
        camera_1 = Camera.from_robot(machine, "camera-1")
        camera_1_return_value = await camera_1.get_images()
        print(f"camera-1 get_images return value: {camera_1_return_value}")

        # arm-1
        arm_1 = Arm.from_robot(machine, "arm-1")
        arm_1_return_value = await arm_1.get_end_position()
        print(f"arm-1 get_end_position return value: {arm_1_return_value}")

        # gripper-1
        gripper_1 = Gripper.from_robot(machine, "gripper-1")
        gripper_1_return_value = await gripper_1.is_moving()
        print(f"gripper-1 is_moving return value: {gripper_1_return_value}")

        # table
        table = Gripper.from_robot(machine, "table")
        table_return_value = await table.is_moving()
        print(f"table is_moving return value: {table_return_value}")

        # Note that the following block is commented out because it may actuate
        # or because its argument semantics are unknown. Use with caution.
        # ocr-model
        # from viam.services.generic import Generic as GenericService
        # ocr_model = GenericService.from_robot(machine, "ocr-model")
        # ocr_model_return_value = await ocr_model.do_command({})
        # print(f"ocr-model do_command return value: {ocr_model_return_value}")


if __name__ == "__main__":
    asyncio.run(main())
