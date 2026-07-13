from models.table import Column
from models.table import Table


DIM_COMPANY = Table(

    name="dim_company",

    table_type="Dimension",

    domain="Core",

    columns=[

        Column("company_key", "INTEGER", False, True),

        Column("company_code", "TEXT"),

        Column("company_name", "TEXT"),

        Column("country", "TEXT"),

        Column("currency", "TEXT")

    ]

)


DIM_BRANCH = Table(

    name="dim_branch",

    table_type="Dimension",

    domain="Core",

    columns=[

        Column("branch_key", "INTEGER", False, True),

        Column("branch_code", "TEXT"),

        Column("branch_name", "TEXT")

    ]

)