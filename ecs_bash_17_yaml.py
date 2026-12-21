import yaml

text = """
service: api
port: 8080
tags:
  - web
  - public
"""
config = yaml.safe_load(text)
print(config["port"])     # 8080 using yaml.safe.load to get yaml file

print(config["service"])   # api
print(config["tags"][1])   # public - depends on arry position