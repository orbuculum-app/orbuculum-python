# GetBotUsage200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **int** |  | [optional] 
**date_from** | **date** |  | [optional] 
**date_to** | **date** |  | [optional] 
**days** | [**List[BotUsageDay]**](BotUsageDay.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.get_bot_usage200_response_data import GetBotUsage200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of GetBotUsage200ResponseData from a JSON string
get_bot_usage200_response_data_instance = GetBotUsage200ResponseData.from_json(json)
# print the JSON string representation of the object
print(GetBotUsage200ResponseData.to_json())

# convert the object into a dict
get_bot_usage200_response_data_dict = get_bot_usage200_response_data_instance.to_dict()
# create an instance of GetBotUsage200ResponseData from a dict
get_bot_usage200_response_data_from_dict = GetBotUsage200ResponseData.from_dict(get_bot_usage200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


