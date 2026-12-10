"""
License
Copyright 2026 Silicon Laboratories Inc. www.silabs.com
*******************************************************************************
The licensor of this software is Silicon Laboratories Inc. Your use of this
software is governed by the terms of Silicon Labs Master Software License
Agreement (MSLA) available at
www.silabs.com/about-us/legal/master-software-license-agreement. This
software is distributed to you in Source Code format and is governed by the
sections of the MSLA applicable to Source Code.
*******************************************************************************
"""

from typing import Any

def kwargs_to_args(**kwargs: Any) -> list[str]:
  """Turn keyword options into Commander CLI arguments.

  Recognized names are translated to their CLI flags. A remaining boolean
  True becomes a bare flag, False and None are omitted, and every other value is
  forwarded as `--key value`. Zero is kept as "0".
  """
  args = []

  # Temporary connection options
  if serial_number := kwargs.pop("serial_number", None):
    args += ["--serialno", serial_number]
  if ip_address := kwargs.pop("ip_address", None):
    args += ["--ip", ip_address]
  if serial_port := kwargs.pop("serial_port", None):
    args += ["--identifybyserialport", serial_port]

  # Temporary debug options
  if debug_speed := kwargs.pop("debug_speed", None):
    args += ["--speed", str(debug_speed)]
  if debug_tif := kwargs.pop("debug_tif", None):
    args += ["--tif", debug_tif]
  if debug_irpre := kwargs.pop("debug_irpre", None):
    args += ["--irpre", str(debug_irpre)]
  if debug_drpre := kwargs.pop("debug_drpre", None):
    args += ["--drpre", str(debug_drpre)]

  # Other temporary options
  if target_device := kwargs.pop("target_device", None):
    args += ["--device", target_device]

  if kwargs.pop("force", False):
    args += ["--force"]

  if devicexml := kwargs.pop("devicexml", None):
    args += ["--devicexml", devicexml]

  # If there are any remaining kwargs, forward them directly
  for key, value in kwargs.items():
    if value is None:
      continue
    option = f"--{key}"
    if isinstance(value, bool): # option=True -> --option
      if value:
        args += [option]
      else:
        continue
    else:
      args += [option, str(value)]

  return args

def sanitize_args(args: list[str | int | float | None]) -> list[str]:
  # NOTE: We do NOT want to split any args that contain whitespace into multiple args.
  #       There might be filenames or other arguments that have whitespace in them.

  sanitized_args : list[str] = []
  for arg in args:
    # Remove any empty or None elements
    if arg is None:
      continue

    # Stringify any non-string elements
    if not isinstance(arg, str):
      arg = str(arg)

    # Remove any whitespace-only elements
    if arg.strip() == "":
      continue

    # Trim leading and trailing whitespace
    arg = arg.strip()

    sanitized_args.append(arg)

  return sanitized_args
