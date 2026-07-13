from config import DB_FILE

from utils.database import Database

from builders.builder_manager import BuilderManager

from models.core_dimensions import DIM_COMPANY
from models.core_dimensions import DIM_BRANCH

from models.sales_dimensions import (
    DIM_CUSTOMER,
    DIM_PRODUCT,
    DIM_SALES_REP
)

from models.sales_facts import FACT_SALES


db = Database(DB_FILE)

builder = BuilderManager(db)

builder.initialize()

builder.dimension.create(DIM_COMPANY)
builder.dimension.create(DIM_BRANCH)

builder.dimension.create(DIM_CUSTOMER)
builder.dimension.create(DIM_PRODUCT)
builder.dimension.create(DIM_SALES_REP)

builder.fact.create(FACT_SALES)

db.commit()

db.close()

print("DATABASE BUILD SUCCESS")