import os
from importlib import util
from typing import Dict, List, Optional

from src.machine import Machine


class Factory:
    machine_dir: str = "./machines"
    machine_list: List[Machine]

    def __init__(self, config):
        self.config = config["config"]

    def load_machines(self):
        # Validate input directory
        if not os.path.isdir(self.machine_dir):
            raise FileNotFoundError(f"Machine directory does not exist")

        # Store file paths
        file_paths = []

        for filename in os.listdir(self.machine_dir):
            full_path = os.path.abspath(os.path.join(self.machine_dir, filename))
            if os.path.isfile(full_path):
                file_paths.append(full_path)
        try:
            for file_path in file_paths:
                try:
                    self.machine_list.append(self.load_machine_from_path(file_path))
                except Exception as e:
                    raise ImportError(
                        f"Error loading machine from path {file_path}: {e}"
                    )
        except Exception as e:
            raise ImportError(f"Error loading machines: {e}")

        return True

    def load_machine_from_path(self, file_path: str) -> Machine:
        """Dynamically load a machine at runtime
        Allows machines to be added by the user provided they adhere to protocol

        Args:
            file_path: full path to the python file

        Returns:
            A machine module.

        Raises:
            ImportError: If given module cannot be loaded
            FileNotFoundError: If given file cannot be found
            TypeError: If given module does not adhere to the Machine protocol
            ValueError: If the given file is not a python file
        """
        # Validate requested file is a python file
        if not file_path.endswith(".py"):
            raise ValueError(
                "Only python files are supported when importing modules at runtime"
            )

        # Validate file path
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        module_name = os.path.splitext(os.path.basename(file_path))[0]
        print(f"given module name for {file_path} is {module_name}")

        spec = util.spec_from_file_location(module_name, file_path)
        if spec is not None:
            module = util.module_from_spec(spec)
        else:
            raise ImportError(
                f"File at {file_path} was not recognised as a python module"
            )

        if not isinstance(module, Machine):
            raise TypeError(
                f"Module {module_name} does not adhere to the Machine protocol"
            )

        return module

    def buildMachine() -> Machine:
        pass
