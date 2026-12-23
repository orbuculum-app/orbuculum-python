# GetBotUsage200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**GetBotUsage200ResponseData**](GetBotUsage200ResponseData.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.get_bot_usage200_response import GetBotUsage200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetBotUsage200Response from a JSON string
get_bot_usage200_response_instance = GetBotUsage200Response.from_json(json)
# print the JSON string representation of the object
print(GetBotUsage200Response.to_json())

# convert the object into a dict
get_bot_usage200_response_dict = get_bot_usage200_response_instance.to_dict()
# create an instance of GetBotUsage200Response from a dict
get_bot_usage200_response_from_dict = GetBotUsage200Response.from_dict(get_bot_usage200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


