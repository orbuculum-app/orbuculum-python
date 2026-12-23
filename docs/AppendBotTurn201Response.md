# AppendBotTurn201Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** |  | [optional] 
**data** | [**BotTurn**](BotTurn.md) |  | [optional] 

## Example

```python
from orbuculum_client.models.append_bot_turn201_response import AppendBotTurn201Response

# TODO update the JSON string below
json = "{}"
# create an instance of AppendBotTurn201Response from a JSON string
append_bot_turn201_response_instance = AppendBotTurn201Response.from_json(json)
# print the JSON string representation of the object
print(AppendBotTurn201Response.to_json())

# convert the object into a dict
append_bot_turn201_response_dict = append_bot_turn201_response_instance.to_dict()
# create an instance of AppendBotTurn201Response from a dict
append_bot_turn201_response_from_dict = AppendBotTurn201Response.from_dict(append_bot_turn201_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


