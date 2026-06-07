import json
import math
from urllib.parse import parse_qs

from PIL.ImageChops import offset

from odoo import http
from odoo.http import request


def invalid_response(error, status, pagination_info):
    response_body ={
        'error': error,

    }
    if pagination_info:
        response_body ['pagination_info'] = pagination_info
    return request.make_json_response(response_body, status=status)



def valid_response(data, status):
    response_body ={
        'message': "successful",
        'data': data
    }
    return request.make_json_response(response_body, status=status)

class PropertyApi(http.Controller):
    ######################Create operation#########################
    # @http.route("/v1/property", methods=["POST"], type="http", auth="none", csrf=False)
    # def post_property(self):
    #     args = request.httprequest.data.decode()
    #     vals = json.loads(args)
    #     if not vals.get('name'):
    #         return request.make_json_response({
    #             "message": "Name is required",
    #         }, status=400)
    #     try:
    #         res = request.env['property'].sudo().create(vals)
    #         if res:
    #             return request.make_json_response({
    #                 "message": "Property has been created successfully",
    #                 "id": res.id,
    #                 "name": res.name,
    #             }, status=201)
    #     except Exception as error:
    #         return request.make_json_response({
    #             "message": error,
    #         }, status=400)
#############################################################################
    @http.route("/v1/property", methods=["POST"], type="http", auth="none", csrf=False)
    def post_property(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        if not vals.get('name'):
            return request.make_json_response({
                "message": "Name is required",
            }, status=400)
        try:
           # res = request.env['property'].sudo().create(vals)
           cr = request.evn.cr
           colums = ', '.join(vals.keys())
           values = ', '.join(['%s'] * len(vals))
           query = f"""INSERT INTO property({colums}) VALUES ({values}) RETURNING id, name, postcode"""
           cr.execute(query, tuple(vals.values()))
           res=cr.fetchone()
           print(res)
           if res:
                return request.make_json_response({
                "message": "Property has been created successfully",
                     "id": res[0],
                    "name": res[1],
                    "postcode": res[2],
                 }, status=201)
        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)
    ######################Update operation#########################

    @http.route("/v1/property/<int:property_id>", methods=["PUT"], type="http", auth="none", csrf=False)
    def update_property(self, property_id):
        try:
            property_id = request.env['property'].sudo().search([('id', '=', property_id)])
            if not property_id:
                return request.make_json_response({
                    "message": "Property does not exist",
                }, status=400)
            args = request.httprequest.data.decode()
            vals = json.loads(args)
            property_id.write(vals)
            return request.make_json_response({
                "message": "Property has been Updated successfully",
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)
        ############################Read################################
    @http.route("/v1/property/<int:property_id>", methods=["GET"], type="http", auth="none", csrf=False)
    def get_property(self, property_id):
            try:
                property_id = request.env['property'].sudo().search([('id', '=', property_id)])
                if not property_id:
                    return invalid_response( "ID does not exist", status=400)
                return valid_response({
                    "id": property_id.id,
                    "name": property_id.name,
                    "description": property_id.description,
                    "ref": property_id.ref,
                    "bedrooms": property_id.bedrooms ,
                }, status=200)
            except Exception as error:
                return request.make_json_response({
                    "message": error,
                }, status=400)

        ######################delete##########################
    @http.route("/v1/property/<int:property_id>", methods=["DELETE"], type="http", auth="none", csrf=False)
    def delete_property(self, property_id):
        try:
            property_id = request.env['property'].sudo().search([('id', '=', property_id)])
            if not property_id:
                return request.make_json_response({
                    "message": "Property does not exist",
                }, status=400)
            property_id.unlink()
            return request.make_json_response({
                "message": "Property has been deleted successfully",
                }, status=200)
        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)
        #############################get list of records ############################

    @http.route("/v1/properties", methods=["GET"], type="http", auth="none", csrf=False)
    def get_property_list(self):
        try:
            params = parse_qs(request.httprequest.data.decode('utf-8'))
            property_domain = []
            page = offset = None
            limit =5
            if params:
              if params.get('limit'):
                  limit = int(params.get('limit')[0])
              if params.get('page'):
                  page = int(params.get('page')[0])
            if page:
                offset = (page*limit) - limit

            if params.get('state'):
                property_domain += ['state', '=', params.get(['state'][0])]
            property_ids = request.env['property'].sudo().search(property_domain, offset=offset,limit=limit,  order='id desc')# هنا هو عايز اعرض كل الحقول حسب شرط معين بدخلو المستخدم مثلا هنا داير الحقول حسب انو الstate تساوي الحاله البدخله
            property_count= request.env['property'].sudo().search_count(property_domain)
            if not property_ids:
                return request.make_json_response({
                    "message": "there are  not record",
                }, status=400)
            return valid_response([{
                "id": property_id.id,
                "name": property_id.name,
                "description": property_id.description,
                "ref": property_id.ref,
                "bedrooms": property_id.bedrooms,
            } for property_id in property_ids],pagination_info={
                'page':page if page else 1,
                'limit': limit,
                'pages': math.ceil(property_count /limit) if limit else 1,
                'count': property_count
            } , status=200)
        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)
#########################################################








