from typing import TypedDict, List, Dict

class ClaimState(TypedDict):
    claim_id: str
    pages: List[str]
    classified_pages: Dict[str, List[str]]
    id_data: dict
    discharge_data: dict
    bill_data: dict
    final_output: dict