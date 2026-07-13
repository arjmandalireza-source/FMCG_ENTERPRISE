from dataclasses import dataclass, field
from typing import List


@dataclass
class Column:
    name: str
    datatype: str
    nullable: bool = True
    primary_key: bool = False
    unique: bool = False
    default: str | None = None


@dataclass
class ForeignKey:
    column: str
    ref_table: str
    ref_column: str


@dataclass
class Index:
    name: str
    columns: List[str]
    unique: bool = False


@dataclass
class Table:

    name: str

    table_type: str

    domain: str

    columns: List[Column] = field(default_factory=list)

    foreign_keys: List[ForeignKey] = field(default_factory=list)

    indexes: List[Index] = field(default_factory=list)