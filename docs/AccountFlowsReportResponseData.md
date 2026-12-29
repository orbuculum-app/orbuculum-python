# AccountFlowsReportResponseData

Account flows report payload

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**flows** | [**List[AccountFlowsReportResponseDataFlowsInner]**](AccountFlowsReportResponseDataFlowsInner.md) | One row per sender account and receiver account; A to B and B to A are two rows. Sorted by basic_amount, largest first, rows with a null basic_amount last, then by sender_account_id and receiver_account_id. No paging. | 
**basic_currency** | [**ReportBasicCurrency**](ReportBasicCurrency.md) |  | 
**timezone** | **str** | The zone the period was read in | 
**date_from** | **date** | The applied first day | 
**date_to** | **date** | The applied last day | 
**warnings** | [**List[ReportRateWarning]**](ReportRateWarning.md) | Currencies converted without a rate of their own month, one entry per currency, sorted by currency. A no_rate entry says that the sum in the basic currency is not known. | 

## Example

```python
from orbuculum_client.models.account_flows_report_response_data import AccountFlowsReportResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of AccountFlowsReportResponseData from a JSON string
account_flows_report_response_data_instance = AccountFlowsReportResponseData.from_json(json)
# print the JSON string representation of the object
print(AccountFlowsReportResponseData.to_json())

# convert the object into a dict
account_flows_report_response_data_dict = account_flows_report_response_data_instance.to_dict()
# create an instance of AccountFlowsReportResponseData from a dict
account_flows_report_response_data_from_dict = AccountFlowsReportResponseData.from_dict(account_flows_report_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


