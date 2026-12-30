# UpdateAccountRequest

Request body for updating an existing account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**workspace_id** | **int** | Workspace ID | 
**id** | **int** | Account ID to update | 
**name** | **str** | New account name. Unique together with the account&#39;s entity_id and currency_id, an empty name included: a duplicate answers 422 (409 when a concurrent request wins the race). | [optional] 
**currency_id** | **int** | Currency ID | [optional] 
**entity_id** | **int** | Entity ID | [optional] 
**hidden** | **bool** | Whether account is hidden (true/false; 1/0 also accepted) | [optional] 
**hide_balances** | **bool** | Whether balances are hidden (true/false; 1/0 also accepted) | [optional] 
**commission_enabled** | **bool** | Whether commission is enabled (true/false; 1/0 also accepted) | [optional] 
**commission_appliance** | **int** | Commission appliance type | [optional] 
**commission_sender_account** | **int** | Commission sender account ID | [optional] 
**commission_receiver_account** | **int** | Commission receiver account ID | [optional] 
**limited** | **bool** | Whether the account has transaction limitations (true/false; 1/0 also accepted) | [optional] 
**api_id** | **str** | External API ID | [optional] 
**type** | **int** | Account type | [optional] 
**tags** | **List[int]** | Array of account group IDs. A list replaces the account&#39;s tags with exactly these IDs; [] removes all tags. Omit / null to leave tags unchanged. | [optional] 
**initial_balance** | **str** | Account initial balance amount (positive or negative numeric string). Accepts &#39;&#39;, &#39;0&#39;, &#39;0.00&#39; to delete an existing initial balance transaction. Omit / null to leave initial balance unchanged. | [optional] 
**import_dust_threshold** | **str** | Dust threshold for blockchain imports into this account, a non-negative decimal in the account currency. A blockchain import preview leaves rows whose amount before rounding is below it unselected. Omit or send null to keep it; send an empty string to return to the token default (ETH 0.0001, USD stablecoins 0.01); it never acts below one unit of the account precision. | [optional] 
**kind** | **str** | What a type 1 account (Counterparty debt / Asset) holds: debt &#x3D; somebody owes somebody, asset &#x3D; a thing or right the person owns. Omit to keep it; send null to clear it. A non-null kind is allowed only when the account&#39;s resulting type is 1; changing the type away from 1 clears it; an unknown code or another type answers 422 (details[].field &#x3D; kind). | [optional] 

## Example

```python
from orbuculum_client.models.update_account_request import UpdateAccountRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateAccountRequest from a JSON string
update_account_request_instance = UpdateAccountRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateAccountRequest.to_json())

# convert the object into a dict
update_account_request_dict = update_account_request_instance.to_dict()
# create an instance of UpdateAccountRequest from a dict
update_account_request_from_dict = UpdateAccountRequest.from_dict(update_account_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


