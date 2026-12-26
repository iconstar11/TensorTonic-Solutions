import numpy as np

def bank_conflict_analysis(byte_addresses: np.ndarray, num_banks: int = 32, bank_width_bytes: int = 4) -> dict:
    """
    Returns a dict of int64 arrays: bank_ids and conflict_degree.
    """
    # Bank used by each lane
    bank_ids = (byte_addresses // bank_width_bytes) % num_banks

    # Drop duplicate addresses (broadcast), then find their banks
    unique_addresses = np.unique(byte_addresses)
    unique_banks = (unique_addresses // bank_width_bytes) % num_banks

    # For each lane, count unique addresses in the same bank
    conflict_degree = (bank_ids[:, None] == unique_banks).sum(axis=1)

    return {
        "bank_ids": bank_ids.astype(np.int64),
        "conflict_degree": conflict_degree.astype(np.int64),
    }
