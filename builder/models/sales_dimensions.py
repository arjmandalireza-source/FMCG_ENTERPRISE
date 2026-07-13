from models.table import Table, Column


DIM_CUSTOMER = Table(

    name="dim_customer",

    table_type="Dimension",

    domain="Sales",

    columns=[

        Column("customer_key","INTEGER",False,True),

        Column("customer_code","TEXT"),

        Column("customer_name","TEXT"),

        Column("customer_group","TEXT"),

        Column("channel","TEXT"),

        Column("province","TEXT"),

        Column("city","TEXT"),

        Column("credit_limit","REAL"),

        Column("payment_term","INTEGER"),

        Column("active","INTEGER")

    ]

)


DIM_PRODUCT = Table(

    name="dim_product",

    table_type="Dimension",

    domain="Sales",

    columns=[

        Column("product_key","INTEGER",False,True),

        Column("product_code","TEXT"),

        Column("product_name","TEXT"),

        Column("brand","TEXT"),

        Column("category","TEXT"),

        Column("unit","TEXT"),

        Column("list_price","REAL"),

        Column("standard_cost","REAL"),

        Column("active","INTEGER")

    ]

)


DIM_SALES_REP = Table(

    name="dim_sales_rep",

    table_type="Dimension",

    domain="Sales",

    columns=[

        Column("sales_rep_key","INTEGER",False,True),

        Column("sales_rep_code","TEXT"),

        Column("sales_rep_name","TEXT"),

        Column("branch","TEXT"),

        Column("mobile","TEXT"),

        Column("active","INTEGER")

    ]

)