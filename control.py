#!/usr/bin/env python3
"""
Simple ESPHome API control script
Usage: python3 control.py
"""

import asyncio
import sys

try:
    from aioesphomeapi import APIClient
except ImportError:
    print("Error: aioesphomeapi not installed")
    print("Install it with: pip install aioesphomeapi")
    sys.exit(1)

HOST = "192.168.100.31"
PASSWORD = ""  # No password for native API
ENCRYPTION_KEY = "fabu41a6lIgZKCjPkhZ4kK38EC1vLwxr8S0rePFVgJ0="

async def turn_on_3000k():
    """Turn on light with 3000K warm white"""
    client = APIClient(HOST, 6053, PASSWORD, noise_psk=ENCRYPTION_KEY)

    try:
        await client.connect(login=True)
        print(f"Connected to {HOST}")

        # Get list of entities
        entities = await client.list_entities_services()

        # Find the light entity
        light_key = None
        for entity in entities[0]:
            if hasattr(entity, 'object_id') and 'led_strip' in entity.object_id:
                light_key = entity.key
                print(f"Found light: {entity.name} (key: {light_key})")
                break

        if light_key is None:
            print("Error: Could not find light entity")
            return

        # Turn on with 3000K color (warm white)
        # 3000K RGB values: (255, 181, 107) normalized to (1.0, 0.71, 0.42)
        from aioesphomeapi import LightCommandRequest

        await client.light_command(
            key=light_key,
            state=True,
            brightness=1.0,
            red=1.0,
            green=0.71,
            blue=0.42
        )

        print("✅ Turned on light with 3000K warm white!")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        await client.disconnect()

if __name__ == "__main__":
    asyncio.run(turn_on_3000k())
