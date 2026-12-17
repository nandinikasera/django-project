from ..models import User, Faculty
from ..utility.data_validator import DataValidator
from .base_dao import BaseDao


class FacultyDao(BaseDao):


    def  get_unique_key(self):
        return "email"

    def get_model(self):
        return Faculty

    def get_label(self):
        return "Email"

    def get_where_clause(self, query, params):
        value=params.get("first_name","")

        if DataValidator.is_not_null(value):
            query=query.filter(first_name__istartswith=value.strip)

        return query




