from models.table import Table, Column, ForeignKey, Index


FACT_SALES = Table(

    name="fact_sales",

    table_type="Fact",

    domain="Sales",

    columns=[

        Column("sales_key","INTEGER",False,True),

        Column("date_key","INTEGER",False),

        Column("company_key","INTEGER",False),

        Column("branch_key","INTEGER",False),

        Column("customer_key","INTEGER",False),

        Column("product_key","INTEGER",False),

        Column("sales_rep_key","INTEGER",False),

        Column("invoice_no","TEXT"),

        Column("invoice_line","INTEGER"),

        Column("qty","REAL"),

        Column("gross_amount","REAL"),

        Column("discount_amount","REAL"),

        Column("tax_amount","REAL"),

        Column("net_amount","REAL"),

        Column("cost_amount","REAL"),

        Column("profit_amount","REAL")

    ],

    foreign_keys=[

        ForeignKey("company_key","dim_company","company_key"),

        ForeignKey("branch_key","dim_branch","branch_key"),

        ForeignKey("customer_key","dim_customer","customer_key"),

        ForeignKey("product_key","dim_product","product_key"),

        ForeignKey("sales_rep_key","dim_sales_rep","sales_rep_key")

    ],

    indexes=[

        Index("idx_sales_date",["date_key"]),

        Index("idx_sales_company",["company_key"]),

        Index("idx_sales_branch",["branch_key"]),

        Index("idx_sales_customer",["customer_key"]),

        Index("idx_sales_product",["product_key"]),

        Index("idx_sales_rep",["sales_rep_key"])

    ]

)