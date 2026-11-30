from opentrons import protocol_api
import itertools
from opentrons.protocol_api import SINGLE


metadata = {
    'protocolName': 'Protein Design PCR 81 8 channel',
    'author': 'LDRD team ',
    'description': 'PCR for Protein Design 81 reagents',
    'source': 'FlexAS/pd_pcr_81.py'
}

requirements = {"robotType": "Flex", "apiLevel": "2.20"}


def run(protocol: protocol_api.ProtocolContext):
    # Very basic test to check that the OT-Flex node responds correctly.

    chute = protocol.load_waste_chute()
    pcr_plate = protocol.load_labware('nest_96_wellplate_100ul_pcr_full_skirt', "A4")
    protocol.move_labware(labware=pcr_plate, new_location="B4", use_gripper=True)

