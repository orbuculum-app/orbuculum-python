# GetBotConversation200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conversation_id** | **str** |  | [optional] 
**turns** | [**List[BotTurn]**](BotTurn.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.get_bot_conversation200_response_data import GetBotConversation200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of GetBotConversation200ResponseData from a JSON string
get_bot_conversation200_response_data_instance = GetBotConversation200ResponseData.from_json(json)
# print the JSON string representation of the object
print(GetBotConversation200ResponseData.to_json())

# convert the object into a dict
get_bot_conversation200_response_data_dict = get_bot_conversation200_response_data_instance.to_dict()
# create an instance of GetBotConversation200ResponseData from a dict
get_bot_conversation200_response_data_from_dict = GetBotConversation200ResponseData.from_dict(get_bot_conversation200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


