# DeleteBotConversationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** |  | 
**conversation_id** | **str** |  | 

## Example

```python
from orbuculum_client.models.delete_bot_conversation_request import DeleteBotConversationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DeleteBotConversationRequest from a JSON string
delete_bot_conversation_request_instance = DeleteBotConversationRequest.from_json(json)
# print the JSON string representation of the object
print(DeleteBotConversationRequest.to_json())

# convert the object into a dict
delete_bot_conversation_request_dict = delete_bot_conversation_request_instance.to_dict()
# create an instance of DeleteBotConversationRequest from a dict
delete_bot_conversation_request_from_dict = DeleteBotConversationRequest.from_dict(delete_bot_conversation_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


