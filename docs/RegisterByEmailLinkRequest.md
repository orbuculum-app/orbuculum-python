# RegisterByEmailLinkRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | 
**password** | **str** |  | 
**username** | **str** |  | [optional] 
**locale** | **str** | Language of the mail to an address with no account, and of the account the link creates: en-US, uk or es. Any other value, or none, means en-US and never refuses the request. | [optional] 

## Example

```python
from orbuculum_client.models.register_by_email_link_request import RegisterByEmailLinkRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RegisterByEmailLinkRequest from a JSON string
register_by_email_link_request_instance = RegisterByEmailLinkRequest.from_json(json)
# print the JSON string representation of the object
print(RegisterByEmailLinkRequest.to_json())

# convert the object into a dict
register_by_email_link_request_dict = register_by_email_link_request_instance.to_dict()
# create an instance of RegisterByEmailLinkRequest from a dict
register_by_email_link_request_from_dict = RegisterByEmailLinkRequest.from_dict(register_by_email_link_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


