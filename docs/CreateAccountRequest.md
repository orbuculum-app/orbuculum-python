# CreateAccountRequest

Request body for creating a new account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | Workspace ID | 
**entity_id** | **int** | Entity ID | 
**name** | **str** | Account name (optional, defaults to empty string when omitted) Unique together with entity_id and currency_id, an empty name included: a duplicate answers 422 (409 when a concurrent request wins the race). | [optional] 
**currency_id** | **int** | Currency ID | [optional] 
**hidden** | **bool** | Whether account is hidden (true/false; 1/0 also accepted) | [optional] 
**hide_balances** | **bool** | Whether balances are hidden (true/false; 1/0 also accepted) | [optional] 
**commission_enabled** | **bool** | Whether commission is enabled (true/false; 1/0 also accepted) | [optional] 
**commission_appliance** | **int** | Commission appliance type | [optional] 
**commission_sender_account** | **int** | Commission sender account ID | [optional] 
**commission_receiver_account** | **int** | Commission receiver account ID | [optional] 
**limited** | **bool** | Whether the account has transaction limitations (true/false; 1/0 also accepted) | [optional] 
**api_id** | **str** | External API ID | [optional] 
**type** | **str** | Account type id (integer or integer string). Omitted or null: the entity&#39;s own type. A new account may take only: under entity type 1 → 1; 2 → 2; 9 → 9; 10 → 10, 11, 12; TYPE_IGNORE 3 under any non-legacy entity (an IGNORE entity takes any current type). Legacy types 0 (PoL), 5, 6, 7, 8 and other values answer 422 (details[].field &#x3D; type). | [optional] 
**initial_balance** | **str** | Initial balance amount (positive or negative) | [optional] 
**tags** | **List[int]** | Array of account group IDs of this workspace, at most 50. More than 50 ids, or an id that is not an account group of this workspace, fails the request with 400; a non-integer id fails it with 422. | [optional] 
**kind** | **str** | What a type 1 account (Counterparty debt / Asset) holds: debt &#x3D; somebody owes somebody, asset &#x3D; a thing or right the person owns. Omitted or null: not stated. A non-null kind is allowed only when the new account&#39;s type is 1; an unknown code or another type answers 422 (details[].field &#x3D; kind). | [optional] 

## Example

```python
from orbuculum_client.models.create_account_request import CreateAccountRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CreateAccountRequest from a JSON string
create_account_request_instance = CreateAccountRequest.from_json(json)
# print the JSON string representation of the object
print(CreateAccountRequest.to_json())

# convert the object into a dict
create_account_request_dict = create_account_request_instance.to_dict()
# create an instance of CreateAccountRequest from a dict
create_account_request_from_dict = CreateAccountRequest.from_dict(create_account_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


