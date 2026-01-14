import phonenumbers
import opencage
from myphone import number
import folium

key ="0229a5b3ca064f97adfe2e0232b24f74"

from phonenumbers import geocoder

number =input("Enter phone number with country code: ")
pepnumber =phonenumbers.parse(number)
location = geocoder.description_for_number(pepnumber,"en")
print(location)

from phonenumbers import carrier
service_provider = phonenumbers.parse(number)
service = carrier.name_for_number(service_provider,"en")
print(service)

from opencage.geocoder import OpenCageGeocode
geocoder = OpenCageGeocode(key)
query = str(location)
result = geocoder.geocode(query)

lat= result[0]['geometry']['lat']
lng = result[0]['geometry']['lng']
print(lat,lng)


myMap = folium.Map(location=[lat,lng],zoom_start=9)
folium.Marker([lat,lng],popup=location).add_to((myMap))
myMap.save("mylocation.html")