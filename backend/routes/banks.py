"""
Bank and customer routes.
"""
from fastapi import APIRouter, HTTPException
from backend.models.schemas import BankListResponse, BankInfo, CustomerSummary, CustomerDetail
from backend.services.model_service import model_service
from backend.config import BANKS

router = APIRouter(prefix="/api", tags=["Banks & Customers"])


@router.get("/banks", response_model=BankListResponse)
async def get_banks():
    """Get list of all banks with customer counts."""
    return BankListResponse(
        banks=[
            BankInfo(id=bank, name=f"Bank {bank}", customers=len(model_service.bank_data[bank]))
            for bank in BANKS
        ]
    )


@router.get("/bank/{bank_id}/customers", response_model=dict)
async def get_bank_customers(bank_id: str):
    """Get list of customers in a bank."""
    if bank_id not in model_service.bank_data:
        raise HTTPException(status_code=400, detail="Invalid bank ID")

    df = model_service.bank_data[bank_id]
    customers = []
    for idx in df.index[:20]:
        customers.append(CustomerSummary(
            id=int(idx),
            limit_bal=float(df.loc[idx, "LIMIT_BAL"]),
            age=float(df.loc[idx, "AGE"]),
            default_status=int(df.loc[idx, "default"]),
        ))
    return {"bank": f"Bank {bank_id}", "customers": [c.model_dump() for c in customers]}


@router.get("/customer/{bank_id}/{customer_id}", response_model=CustomerDetail)
async def get_customer_details(bank_id: str, customer_id: int):
    """Get detailed information about a customer."""
    if bank_id not in model_service.bank_data:
        raise HTTPException(status_code=400, detail="Invalid bank ID")

    df = model_service.bank_data[bank_id]
    if customer_id >= len(df):
        raise HTTPException(status_code=400, detail="Invalid customer ID")

    row = df.iloc[customer_id]
    features = {feat: float(row[feat]) for feat in model_service.feature_names}

    return CustomerDetail(
        customer_id=customer_id,
        bank=f"Bank {bank_id}",
        features=features,
        actual_default=int(row["default"]),
    )
