__author__ = 'Gumilar Ganjar Permana'

import json
import requests


class CuacaBMKG:
    def __init__(self):
        self.domain = 'cuaca.bmkg.go.id'
        self.main_url = 'https://cuaca.bmkg.go.id/'
        self.today_weather_api = 'https://weather.bmkg.go.id/api/presentwx/coord?lon={}&lat={}'
        self.today_warning_api = 'https://cuaca.bmkg.go.id/api/v1/public/weather/warning/ibf'
        self.tomorrow_warning_api = 'https://cuaca.bmkg.go.id/api/v1/public/weather/warning'
        self.forecast_api = 'https://cuaca.bmkg.go.id/api/df/v1/forecast/coord'
        self.weekly_temp_api = 'https://cuaca.bmkg.go.id/api/v1/public/weather/weekly-temperature'
        self.tourism_api = 'https://cuaca.bmkg.go.id/api/v1/tourism/nearest-location'

    def start(self, lat, lon):
        print('Get Data Forecast...')
        print('=================================================')
        try:
            # get location detail and today weather
            location, weather = self.get_today_weather(lat=lat, lon=lon)

            # get today warning
            today_warning = self.get_today_warning(lat=lat, lon=lon)

            # get tomorrow warning
            tomorrow_warning = self.get_tomorrow_warning(lat=lat, lon=lon)

            # get forecast data
            forecast = self.get_forecast(lat=lat, lon=lon)

            # get weekly temperature data
            weekly_temp = self.get_weekly_temp(lat=lat, lon=lon)

            # get nearest tourism spot
            tourism_location = self.get_tourism_spot(lat=lat, lon=lon)

            send_data = {
                'location': location,
                'current_weather': weather,
                'warnings': {
                    'today_warning': today_warning,
                    'tomorrow_warning': tomorrow_warning
                },
                'weather_forecast': forecast,
                'weekly_temperature': weekly_temp,
                'nearest_tourism': tourism_location
            }
            return send_data
        except Exception as e:
            print(e)

    def get_today_weather(self, lat, lon):
        print('---Get today weather and location detail---')
        location = None
        weather = None
        try:
            request_result = json.loads(self.get_request(req_url=self.today_weather_api.format(lon, lat)))
            location = request_result['data']['lokasi']
            weather = request_result['data']['cuaca']
            weather.update({
                'ws_knot': weather['ws']*0.539957
            })
        except Exception as e:
            print(e)
        finally:
            return location, weather

    def get_today_warning(self, lat, lon):
        print('---Get today warning detail---')
        today_warning = None
        try:
            params = {
                'lat': lat,
                'long': lon,
                'day': '1',
            }
            request_result = json.loads(self.get_request_with_cookies(api_url=self.today_warning_api, params=params))
            if len(request_result['data']) > 0:
                today_warning = request_result['data'][0]
        except Exception as e:
            print(e)
        finally:
            return today_warning

    def get_tomorrow_warning(self, lat, lon):
        print('---Get tomorrow weather and location detail---')
        tomorrow_warning = None
        try:
            params = {
                'lat': lat,
                'long': lon
            }
            request_result = json.loads(self.get_request_with_cookies(api_url=self.tomorrow_warning_api, params=params))
            tomorrow_warning = request_result['data']['tomorrow']
        except Exception as e:
            print(e)
        finally:
            return tomorrow_warning

    def get_forecast(self, lat, lon):
        print('---Get weather forecast detail---')
        forecast = []
        try:
            params = {
                'lon': lon,
                'lat': lat,
            }

            request_result = json.loads(self.get_request_with_cookies(api_url=self.forecast_api, params=params))
            for list_item in request_result['data'][0]['cuaca']:
                for item in list_item:
                    forecast.append(item)
        except Exception as e:
            print(e)
        finally:
            return forecast

    def get_weekly_temp(self, lat, lon):
        print('---Get weekly temperature data---')
        weekly_temp = None
        try:
            params = {
                'lat': lat,
                'long': lon
            }
            request_result = json.loads(self.get_request_with_cookies(api_url=self.weekly_temp_api, params=params))
            weekly_temp = request_result['data']
        except Exception as e:
            print(e)
        finally:
            return weekly_temp

    def get_tourism_spot(self, lat, lon):
        print('---Get tourism location detail---')
        tourism_location = None
        try:
            params = {
                'lat': lat,
                'long': lon,
                'maxDistance': '100000',
                'limit': '10',
            }
            request_result = json.loads(self.get_request_with_cookies(api_url=self.tourism_api, params=params))
            tourism_location = request_result['data']
        except Exception as e:
            print(e)
        finally:
            return tourism_location

    def get_request(self, req_url):
        try:
            response = requests.get(req_url, timeout=60)
            if response.status_code == 200:
                return response.text
            else:
                print("Error, Status Code {}".format(response.status_code))
        except Exception as e:
            print(e)

    def get_request_with_cookies(self, api_url, params):
        try:
            cookies = {
                'i18n_redirected': 'id',
            }
            headers = {
                'accept': 'application/json, text/plain, */*',
                'accept-language': 'id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7',
                # 'cookie': 'i18n_redirected=id',
                'if-none-match': 'W/"1f77-Fvrv1x/2q1lajvZhE3X4dy8pjCE"',
                'priority': 'u=1, i',
                'referer': 'https://cuaca.bmkg.go.id/',
                'sec-ch-ua': '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors',
                'sec-fetch-site': 'same-origin',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
                'x-api-key': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjFjNWFkZWUxYzY5MzM0NjY2N2EzZWM0MWRlMjBmZWZhNDcxOTNjYzcyZDgwMGRiN2ZmZmFlMWVhYjcxZGYyYjQiLCJpYXQiOjE3MDE1ODMzNzl9.D1VNpMoTUVFOUuQW0y2vSjttZwj0sKBX33KyrkaRMcQ',
            }

            response = requests.get(
                api_url,
                params=params,
                cookies=cookies,
                headers=headers,
            )
            if response.status_code == 200:
                return response.text
            else:
                print("Error, Status Code {}".format(response.status_code))
        except Exception as e:
            print(e)


if __name__ == '__main__':
    CuacaBMKG().start(lat='-6.3112264879', lon='106.6784112075')

