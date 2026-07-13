from builders.metadata_builder import MetadataBuilder
from builders.dimension_builder import DimensionBuilder
from builders.fact_builder import FactBuilder
from builders.view_builder import ViewBuilder
from builders.index_builder import IndexBuilder
from builders.seed_builder import SeedBuilder


class BuilderManager:

    def __init__(self, db):

        self.metadata = MetadataBuilder(db)

        self.dimension = DimensionBuilder(db, self.metadata)

        self.fact = FactBuilder(db, self.metadata)

        self.view = ViewBuilder(db)

        self.index = IndexBuilder(db)

        self.seed = SeedBuilder(db)

    def initialize(self):

        self.metadata.create()