"""Demo Experiment on the RAPID-446 robotic lab at Argonne National Laboratory.

Runs on MADSci 0.8
"""

from pathlib import Path
import helper_functions

from madsci.common.types.experiment_types import ExperimentDesign
from madsci.common.types.parameter_types import ParameterInputFile
from madsci.common.types.resource_types import Asset
from madsci.common.types.step_types import StepDefinition
from madsci.common.types.workflow_types import WorkflowDefinition
from madsci.experiment_application.experiment_script import ExperimentScript




class ExampleExperiment(ExperimentScript):
    """An example application that tests all functionality in the RAPID-446 simulated workcell."""

    experiment_design = ExperimentDesign(
        experiment_name="Example Simulation Experiment",
        experiment_description="Tests all RAPID-446 simulated workcell functionality.",
    )

    def run_experiment(self) -> None:
        """Runs the experiment."""
 
        # directory paths
        app_directory = Path(__file__).parent.parent   
        wf_directory = app_directory / "workflows"
        protocol_directory = app_directory / "protocols"

        # workflow paths
        demo_workflow = wf_directory / "demo_wf.yaml"

        # protocol paths
        demo_ot2_protocol = protocol_directory / "inoculate.py"
        demo_otflex_protocol = protocol_directory / "flex_test.py"


        payload = {
            "current_ot2_protocol": None,
            "current_otflex_protocol": None,
            "ot2_node": "ot2_patrick",
            "tip_box_location": 4,

        }

        # edit the ot-2 protocol
        ot2_replacement_variables = helper_functions.collect_ot2_replacement_variables(payload)
        temp_ot2_file_str = helper_functions.generate_ot2_protocol(demo_ot2_protocol, ot2_replacement_variables)
        payload["current_ot2_protocol"] = temp_ot2_file_str
        payload["current_otflex_protocol"] = demo_otflex_protocol
        ot2_path = Path(payload["current_ot2_protocol"])
        otflex_path = Path(payload["current_otflex_protocol"])

        workflow = self.workcell_client.start_workflow(
            demo_workflow.resolve(),
            file_inputs={
                "ot2_protocol": ot2_path.resolve(),
                "otflex_protocol": otflex_path.resolve(),
            },
            prompt_on_error=True,
        )

        return None


if __name__ == "__main__":
    ExampleExperiment.main(lab_server_url="http://localhost:9000/")  # simulation lab!





