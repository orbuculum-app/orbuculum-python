# AccountFlowsReportResponse

Money moved between accounts over a period, one row per sender account and receiver account

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **int** | Response schema for GET /api/reports/get-account-flows | 
**data** | [**AccountFlowsReportResponseData**](AccountFlowsReportResponseData.md) |  | 

## Example

```python
from orbuculum_client.models.account_flows_report_response import AccountFlowsReportResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AccountFlowsReportResponse from a JSON string
account_flows_report_response_instance = AccountFlowsReportResponse.from_json(json)
# print the JSON string representation of the object
print(AccountFlowsReportResponse.to_json())

# convert the object into a dict
account_flows_report_response_dict = account_flows_report_response_instance.to_dict()
# create an instance of AccountFlowsReportResponse from a dict
account_flows_report_response_from_dict = AccountFlowsReportResponse.from_dict(account_flows_report_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


