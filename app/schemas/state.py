from app.models import State
from app.extensions import ma, db


class StateSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = State
        load_instance = True
        sqla_session = db.session


state_schema = StateSchema()
states_schema = StateSchema(many=True)