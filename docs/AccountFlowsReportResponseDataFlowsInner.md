# AccountFlowsReportResponseDataFlowsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sender_account_id** | **int** |  | 
**receiver_account_id** | **int** |  | 
**sender_amount** | **str** | Sum sent, a decimal in the sender account&#39;s currency | 
**sender_currency_code** | **str** | Code of the sender account&#39;s currency; null when the account has none | 
**receiver_amount** | **str** | Sum received, a decimal in the receiver account&#39;s currency | 
**receiver_currency_code** | **str** | Code of the receiver account&#39;s currency; null when the account has none | 
**basic_amount** | **str** | The converted side&#39;s sum in the basic currency, each calendar month at its own rate as get-pnl with range&#x3D;month values it. The converted side is the P&amp;L account&#39;s when exactly one account is a P&amp;L account, else the sender&#39;s. Null when the converted currency has no rate or the converted account has no currency. | 
**transactions_count** | **int** | Number of transactions in the row | 

## Example

```python
from orbuculum_client.models.account_flows_report_response_data_flows_inner import AccountFlowsReportResponseDataFlowsInner

# TODO update the JSON string below
json = "{}"
# create an instance of AccountFlowsReportResponseDataFlowsInner from a JSON string
account_flows_report_response_data_flows_inner_instance = AccountFlowsReportResponseDataFlowsInner.from_json(json)
# print the JSON string representation of the object
print(AccountFlowsReportResponseDataFlowsInner.to_json())

# convert the object into a dict
account_flows_report_response_data_flows_inner_dict = account_flows_report_response_data_flows_inner_instance.to_dict()
# create an instance of AccountFlowsReportResponseDataFlowsInner from a dict
account_flows_report_response_data_flows_inner_from_dict = AccountFlowsReportResponseDataFlowsInner.from_dict(account_flows_report_response_data_flows_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


