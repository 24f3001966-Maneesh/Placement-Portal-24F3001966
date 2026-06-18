from flask_restful import Resource


class IndexPage(Resource):
    def get(self):
        return {"hello": "world!"}