# orbuculum_client.ReportsApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**export_pnl_pdf**](ReportsApi.md#export_pnl_pdf) | **GET** /api/reports/export-pdf | Export report as PDF
[**export_xlsx**](ReportsApi.md#export_xlsx) | **GET** /api/reports/export-xlsx | Export report as XLSX (Excel)
[**get_account_flows_report**](ReportsApi.md#get_account_flows_report) | **GET** /api/reports/get-account-flows | Get money moved between accounts over a period
[**get_balances_report**](ReportsApi.md#get_balances_report) | **GET** /api/reports/get-balances | Get Balances report data
[**get_cashflow_report**](ReportsApi.md#get_cashflow_report) | **GET** /api/reports/get-cashflow | Get Cash Flow report data
[**get_pnl_report**](ReportsApi.md#get_pnl_report) | **GET** /api/reports/get-pnl | Get P&amp;L report data


# **export_pnl_pdf**
> bytearray export_pnl_pdf(workspace_id, type=type, range=range, project_ids=project_ids, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, date_range_from=date_range_from, date_range_to=date_range_to, timezone=timezone)

Export report as PDF

Export PnL, Cash Flow, or Balances report as a PDF file

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.ReportsApi(api_client)
    workspace_id = 56 # int | 
    type = 1 # int | Report type: 1=PnL (default), 2=Cash Flow, 3=Balances (optional) (default to 1)
    range = month # str | Period granularity, the same vocabulary as periods[].period.kind. (optional) (default to month)
    project_ids = 56 # int |  (optional)
    full_period = False # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    show_totals = True # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to True)
    include_future_periods = False # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    date_range_from = '2013-10-20' # date | Custom date range start (Y-m-d). Applied only with full_period=0; with full_period=1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. (optional)
    date_range_to = '2013-10-20' # date | Custom date range end (Y-m-d). Applied only with full_period=0; with full_period=1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. (optional)
    timezone = 'timezone_example' # str |  (optional)

    try:
        # Export report as PDF
        api_response = api_instance.export_pnl_pdf(workspace_id, type=type, range=range, project_ids=project_ids, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, date_range_from=date_range_from, date_range_to=date_range_to, timezone=timezone)
        print("The response of ReportsApi->export_pnl_pdf:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->export_pnl_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **type** | **int**| Report type: 1&#x3D;PnL (default), 2&#x3D;Cash Flow, 3&#x3D;Balances | [optional] [default to 1]
 **range** | **str**| Period granularity, the same vocabulary as periods[].period.kind. | [optional] [default to month]
 **project_ids** | **int**|  | [optional] 
 **full_period** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **show_totals** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to True]
 **include_future_periods** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **date_range_from** | **date**| Custom date range start (Y-m-d). Applied only with full_period&#x3D;0; with full_period&#x3D;1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. | [optional] 
 **date_range_to** | **date**| Custom date range end (Y-m-d). Applied only with full_period&#x3D;0; with full_period&#x3D;1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. | [optional] 
 **timezone** | **str**|  | [optional] 

### Return type

**bytearray**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | PDF file |  -  |
**400** | Invalid parameters |  -  |
**422** | date_range_from is later than date_range_to, or project_ids names a label that does not exist in this workspace. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | No data for selected period |  -  |
**500** | PDF generation failed |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **export_xlsx**
> bytearray export_xlsx(workspace_id, type, range=range, project_ids=project_ids, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, date_range_from=date_range_from, date_range_to=date_range_to, timezone=timezone)

Export report as XLSX (Excel)

Export PnL, Cash Flow, or Balances report as an Excel file

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.ReportsApi(api_client)
    workspace_id = 56 # int | 
    type = 56 # int | Report type: 1=PnL, 2=Cash Flow, 3=Balances
    range = month # str | Period granularity, the same vocabulary as periods[].period.kind. (optional) (default to month)
    project_ids = 56 # int | Label ID for filtering (optional)
    full_period = False # bool | Boolean (true/false; 1/0 also accepted). 1 = whole period: date_range_from / date_range_to are ignored. 0 = the sent date_range_from / date_range_to, else the default window. Default 0: if omitted and a date range is given, the request is computed for the date range only - the same rule get-pnl / get-cashflow / get-balances apply. (optional) (default to False)
    show_totals = True # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to True)
    include_future_periods = False # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    date_range_from = '2013-10-20' # date | Custom date range start (Y-m-d). Applied only with full_period=0; with full_period=1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. (optional)
    date_range_to = '2013-10-20' # date | Custom date range end (Y-m-d). Applied only with full_period=0; with full_period=1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. (optional)
    timezone = 'timezone_example' # str |  (optional)

    try:
        # Export report as XLSX (Excel)
        api_response = api_instance.export_xlsx(workspace_id, type, range=range, project_ids=project_ids, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, date_range_from=date_range_from, date_range_to=date_range_to, timezone=timezone)
        print("The response of ReportsApi->export_xlsx:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->export_xlsx: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **type** | **int**| Report type: 1&#x3D;PnL, 2&#x3D;Cash Flow, 3&#x3D;Balances | 
 **range** | **str**| Period granularity, the same vocabulary as periods[].period.kind. | [optional] [default to month]
 **project_ids** | **int**| Label ID for filtering | [optional] 
 **full_period** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; whole period: date_range_from / date_range_to are ignored. 0 &#x3D; the sent date_range_from / date_range_to, else the default window. Default 0: if omitted and a date range is given, the request is computed for the date range only - the same rule get-pnl / get-cashflow / get-balances apply. | [optional] [default to False]
 **show_totals** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to True]
 **include_future_periods** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **date_range_from** | **date**| Custom date range start (Y-m-d). Applied only with full_period&#x3D;0; with full_period&#x3D;1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. | [optional] 
 **date_range_to** | **date**| Custom date range end (Y-m-d). Applied only with full_period&#x3D;0; with full_period&#x3D;1 the dates are ignored and the report runs on the whole period - the same rule get-pnl / get-cashflow / get-balances apply, so a file built from their effective_filters echo (full_period, date_range_from, date_range_to) matches the screen. | [optional] 
 **timezone** | **str**|  | [optional] 

### Return type

**bytearray**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | XLSX file |  -  |
**400** | Invalid parameters |  -  |
**422** | date_range_from is later than date_range_to, or project_ids names a label that does not exist in this workspace. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | No data for selected period |  -  |
**500** | XLSX generation failed |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_account_flows_report**
> AccountFlowsReportResponse get_account_flows_report(workspace_id, date_from, date_to, timezone=timezone, project_id=project_id)

Get money moved between accounts over a period

One row per sender account and receiver account: A to B and B to A are two rows. No paging. Only transactions the role sees in the workspace transaction list are counted: both accounts and the label. No account the role cannot see appears. Notes are not flows. Unconfirmed transactions, transactions dated in the future inside the period, and initial-balance transactions inside the period are counted. Both days are included, in timezone. basic_amount is the converted side's sum in the basic currency, valued as get-pnl with range=month values it: each calendar month of the period at the latest rate at or before the end of that month (the end of date_to for the last month), and the months added up. When exactly one account is a P&L account, its own side is converted; otherwise the sent amount. basic_amount is null when the converted currency has no rate (get-pnl counts it as 0), and a no_rate warning names the currency. Such rows stand last. Sorted by basic_amount, largest first, then by the two ids.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.account_flows_report_response import AccountFlowsReportResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.ReportsApi(api_client)
    workspace_id = 56 # int | 
    date_from = '2013-10-20' # date | First day of the period, included, in timezone.
    date_to = '2013-10-20' # date | Last day of the period, included, in timezone.
    timezone = 'timezone_example' # str | IANA zone. Not sent: the request timezone; an unknown name: UTC. The applied zone is echoed. (optional)
    project_id = 56 # int | Label. Not sent or 0: every label the role sees. Unlike get-cashflow, a missing project_id does not mean the default label. (optional)

    try:
        # Get money moved between accounts over a period
        api_response = api_instance.get_account_flows_report(workspace_id, date_from, date_to, timezone=timezone, project_id=project_id)
        print("The response of ReportsApi->get_account_flows_report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->get_account_flows_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **date_from** | **date**| First day of the period, included, in timezone. | 
 **date_to** | **date**| Last day of the period, included, in timezone. | 
 **timezone** | **str**| IANA zone. Not sent: the request timezone; an unknown name: UTC. The applied zone is echoed. | [optional] 
 **project_id** | **int**| Label. Not sent or 0: every label the role sees. Unlike get-cashflow, a missing project_id does not mean the default label. | [optional] 

### Return type

[**AccountFlowsReportResponse**](AccountFlowsReportResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account flows report data |  -  |
**400** | Missing or invalid parameters |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**422** | date_from is later than date_to, or project_id names a label that does not exist in this workspace. project_id&#x3D;0 (all labels) is valid. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_balances_report**
> BalancesReportResponse get_balances_report(workspace_id, range=range, project_id=project_id, date_from=date_from, date_to=date_to, full_period=full_period, include_future_periods=include_future_periods, timezone=timezone, current_only=current_only, remember=remember)

Get Balances report data

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.balances_report_response import BalancesReportResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.ReportsApi(api_client)
    workspace_id = 56 # int | 
    range = month # str | Period granularity, the same vocabulary as periods[].period.kind. Omitted: the remembered value when remember=1, else month. (optional) (default to month)
    project_id = 56 # int |  (optional)
    date_from = '2013-10-20' # date |  (optional)
    date_to = '2013-10-20' # date | Last day of the report (YYYY-MM-DD): the whole day in the working timezone (the timezone parameter, else the request timezone). (optional)
    full_period = True # bool | Boolean (true/false; 1/0 also accepted). 1 = full-period mode: the report runs on the whole period (the window end snaps to a period end); date_from / date_to are then ignored for the calculation but still echoed in effective_filters. 0 = the sent date_from / date_to, else the default window. An explicitly sent value always decides, dates or not; if omitted and a date range is given, the request is computed for the date range only - this request runs and echoes full_period=0, and the remembered view keeps its saved value. Omitted without dates: the saved value with remember=1, else 1. With current_only=1 the run uses the current month window (sent dates are replaced, so the omitted rule does not apply) without changing what is echoed or remembered. (optional) (default to True)
    include_future_periods = False # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    timezone = 'timezone_example' # str |  (optional)
    current_only = False # bool | Return only current month data (first day of month to today). Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    remember = False # bool | Boolean (true/false; 1/0 also accepted). 1 = fill any omitted filter from the caller's saved set and persist the resulting set when it differs from what is stored. 0 or omitted = run on exactly what was sent and leave the saved settings untouched. Any other value is a 400. Note: current_only=1 forces the report's own window and flags, but is never part of what is remembered or echoed. (optional) (default to False)

    try:
        # Get Balances report data
        api_response = api_instance.get_balances_report(workspace_id, range=range, project_id=project_id, date_from=date_from, date_to=date_to, full_period=full_period, include_future_periods=include_future_periods, timezone=timezone, current_only=current_only, remember=remember)
        print("The response of ReportsApi->get_balances_report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->get_balances_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **range** | **str**| Period granularity, the same vocabulary as periods[].period.kind. Omitted: the remembered value when remember&#x3D;1, else month. | [optional] [default to month]
 **project_id** | **int**|  | [optional] 
 **date_from** | **date**|  | [optional] 
 **date_to** | **date**| Last day of the report (YYYY-MM-DD): the whole day in the working timezone (the timezone parameter, else the request timezone). | [optional] 
 **full_period** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; full-period mode: the report runs on the whole period (the window end snaps to a period end); date_from / date_to are then ignored for the calculation but still echoed in effective_filters. 0 &#x3D; the sent date_from / date_to, else the default window. An explicitly sent value always decides, dates or not; if omitted and a date range is given, the request is computed for the date range only - this request runs and echoes full_period&#x3D;0, and the remembered view keeps its saved value. Omitted without dates: the saved value with remember&#x3D;1, else 1. With current_only&#x3D;1 the run uses the current month window (sent dates are replaced, so the omitted rule does not apply) without changing what is echoed or remembered. | [optional] [default to True]
 **include_future_periods** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **timezone** | **str**|  | [optional] 
 **current_only** | **bool**| Return only current month data (first day of month to today). Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **remember** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; fill any omitted filter from the caller&#39;s saved set and persist the resulting set when it differs from what is stored. 0 or omitted &#x3D; run on exactly what was sent and leave the saved settings untouched. Any other value is a 400. Note: current_only&#x3D;1 forces the report&#39;s own window and flags, but is never part of what is remembered or echoed. | [optional] [default to False]

### Return type

[**BalancesReportResponse**](BalancesReportResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Balances report data |  -  |
**400** | Invalid parameters |  -  |
**422** | date_from is later than date_to, or project_id names a label that does not exist in this workspace. project_id&#x3D;0 (all labels) is valid. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_cashflow_report**
> CashflowReportResponse get_cashflow_report(workspace_id, range=range, project_id=project_id, date_from=date_from, date_to=date_to, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, timezone=timezone, current_only=current_only, entity_ids=entity_ids, summary_only=summary_only, granularity=granularity, remember=remember, extended=extended)

Get Cash Flow report data

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.cashflow_report_response import CashflowReportResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.ReportsApi(api_client)
    workspace_id = 56 # int | 
    range = month # str | Period granularity, the same vocabulary as periods[].period.kind. Omitted: the remembered value when remember=1, else month. (optional) (default to month)
    project_id = 56 # int |  (optional)
    date_from = '2013-10-20' # date |  (optional)
    date_to = '2013-10-20' # date |  (optional)
    full_period = True # bool | Boolean (true/false; 1/0 also accepted). 1 = full-period mode: the report runs on the whole period (the window end snaps to a period end); date_from / date_to are then ignored for the calculation but still echoed in effective_filters. 0 = the sent date_from / date_to, else the default window. An explicitly sent value always decides, dates or not; if omitted and a date range is given, the request is computed for the date range only - this request runs and echoes full_period=0, and the remembered view keeps its saved value. Omitted without dates: the saved value with remember=1, else 1. With current_only=1 the run uses the current month window (sent dates are replaced, so the omitted rule does not apply) without changing what is echoed or remembered. (optional) (default to True)
    show_totals = True # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to True)
    include_future_periods = False # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    timezone = 'timezone_example' # str |  (optional)
    current_only = False # bool | Return only current month data (first day of month to today). Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    entity_ids = 'entity_ids_example' # str | Comma-separated entity IDs to filter by (optional)
    summary_only = False # bool | Boolean (true/false; 1/0 also accepted). Return only summary rows (1=yes, 0=no) (deprecated: accepted for backward compatibility, no effect on the response — derive from periods) (optional) (default to False)
    granularity = month # str | Data granularity: month or quarter (deprecated: accepted for backward compatibility, no effect on the response — derive from periods) (optional) (default to month)
    remember = False # bool | Boolean (true/false; 1/0 also accepted). 1 = fill any omitted filter from the caller's saved set and persist the resulting set when it differs from what is stored. 0 or omitted = run on exactly what was sent and leave the saved settings untouched. Any other value is a 400. Note: current_only=1 forces the report's own window and flags, but is never part of what is remembered or echoed. (optional) (default to False)
    extended = False # bool | Boolean (true/false; 1/0 also accepted). 1 = add the legacy ReportCf extras: every row carries `category`, and quarter/year rollup periods are interleaved into `periods` when show_totals is on and range is quarter, month, week or day. 0 or omitted = the response is unchanged. Not remembered and not echoed in effective_filters. Any other value is a 400. (optional) (default to False)

    try:
        # Get Cash Flow report data
        api_response = api_instance.get_cashflow_report(workspace_id, range=range, project_id=project_id, date_from=date_from, date_to=date_to, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, timezone=timezone, current_only=current_only, entity_ids=entity_ids, summary_only=summary_only, granularity=granularity, remember=remember, extended=extended)
        print("The response of ReportsApi->get_cashflow_report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->get_cashflow_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **range** | **str**| Period granularity, the same vocabulary as periods[].period.kind. Omitted: the remembered value when remember&#x3D;1, else month. | [optional] [default to month]
 **project_id** | **int**|  | [optional] 
 **date_from** | **date**|  | [optional] 
 **date_to** | **date**|  | [optional] 
 **full_period** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; full-period mode: the report runs on the whole period (the window end snaps to a period end); date_from / date_to are then ignored for the calculation but still echoed in effective_filters. 0 &#x3D; the sent date_from / date_to, else the default window. An explicitly sent value always decides, dates or not; if omitted and a date range is given, the request is computed for the date range only - this request runs and echoes full_period&#x3D;0, and the remembered view keeps its saved value. Omitted without dates: the saved value with remember&#x3D;1, else 1. With current_only&#x3D;1 the run uses the current month window (sent dates are replaced, so the omitted rule does not apply) without changing what is echoed or remembered. | [optional] [default to True]
 **show_totals** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to True]
 **include_future_periods** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **timezone** | **str**|  | [optional] 
 **current_only** | **bool**| Return only current month data (first day of month to today). Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **entity_ids** | **str**| Comma-separated entity IDs to filter by | [optional] 
 **summary_only** | **bool**| Boolean (true/false; 1/0 also accepted). Return only summary rows (1&#x3D;yes, 0&#x3D;no) (deprecated: accepted for backward compatibility, no effect on the response — derive from periods) | [optional] [default to False]
 **granularity** | **str**| Data granularity: month or quarter (deprecated: accepted for backward compatibility, no effect on the response — derive from periods) | [optional] [default to month]
 **remember** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; fill any omitted filter from the caller&#39;s saved set and persist the resulting set when it differs from what is stored. 0 or omitted &#x3D; run on exactly what was sent and leave the saved settings untouched. Any other value is a 400. Note: current_only&#x3D;1 forces the report&#39;s own window and flags, but is never part of what is remembered or echoed. | [optional] [default to False]
 **extended** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; add the legacy ReportCf extras: every row carries &#x60;category&#x60;, and quarter/year rollup periods are interleaved into &#x60;periods&#x60; when show_totals is on and range is quarter, month, week or day. 0 or omitted &#x3D; the response is unchanged. Not remembered and not echoed in effective_filters. Any other value is a 400. | [optional] [default to False]

### Return type

[**CashflowReportResponse**](CashflowReportResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Cash Flow report data |  -  |
**400** | Invalid parameters |  -  |
**422** | date_from is later than date_to, or project_id / entity_ids name an id that does not exist in this workspace. project_id&#x3D;0 (all labels) is valid. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pnl_report**
> PnlReportResponse get_pnl_report(workspace_id, range=range, project_ids=project_ids, date_from=date_from, date_to=date_to, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, timezone=timezone, current_only=current_only, remember=remember)

Get P&L report data

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.pnl_report_response import PnlReportResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.ReportsApi(api_client)
    workspace_id = 56 # int | 
    range = month # str | Period granularity, the same vocabulary as periods[].period.kind. Omitted: the remembered value when remember=1, else month. (optional) (default to month)
    project_ids = 56 # int |  (optional)
    date_from = '2013-10-20' # date |  (optional)
    date_to = '2013-10-20' # date |  (optional)
    full_period = True # bool | Boolean (true/false; 1/0 also accepted). 1 = full-period mode: the report runs on the whole period (the window end snaps to a period end); date_from / date_to are then ignored for the calculation but still echoed in effective_filters. 0 = the sent date_from / date_to, else the default window. An explicitly sent value always decides, dates or not; if omitted and a date range is given, the request is computed for the date range only - this request runs and echoes full_period=0, and the remembered view keeps its saved value. Omitted without dates: the saved value with remember=1, else 1. With current_only=1 the run uses the current month window (sent dates are replaced, so the omitted rule does not apply) without changing what is echoed or remembered. (optional) (default to True)
    show_totals = True # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to True)
    include_future_periods = False # bool | Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    timezone = 'timezone_example' # str |  (optional)
    current_only = False # bool | Return only current month data (first day of month to today). Boolean (true/false; 1/0 also accepted). (optional) (default to False)
    remember = False # bool | Boolean (true/false; 1/0 also accepted). 1 = fill any omitted filter from the caller's saved set and persist the resulting set when it differs from what is stored. 0 or omitted = run on exactly what was sent and leave the saved settings untouched. Any other value is a 400. Note: current_only=1 forces the report's own window and flags, but is never part of what is remembered or echoed. (optional) (default to False)

    try:
        # Get P&L report data
        api_response = api_instance.get_pnl_report(workspace_id, range=range, project_ids=project_ids, date_from=date_from, date_to=date_to, full_period=full_period, show_totals=show_totals, include_future_periods=include_future_periods, timezone=timezone, current_only=current_only, remember=remember)
        print("The response of ReportsApi->get_pnl_report:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ReportsApi->get_pnl_report: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **range** | **str**| Period granularity, the same vocabulary as periods[].period.kind. Omitted: the remembered value when remember&#x3D;1, else month. | [optional] [default to month]
 **project_ids** | **int**|  | [optional] 
 **date_from** | **date**|  | [optional] 
 **date_to** | **date**|  | [optional] 
 **full_period** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; full-period mode: the report runs on the whole period (the window end snaps to a period end); date_from / date_to are then ignored for the calculation but still echoed in effective_filters. 0 &#x3D; the sent date_from / date_to, else the default window. An explicitly sent value always decides, dates or not; if omitted and a date range is given, the request is computed for the date range only - this request runs and echoes full_period&#x3D;0, and the remembered view keeps its saved value. Omitted without dates: the saved value with remember&#x3D;1, else 1. With current_only&#x3D;1 the run uses the current month window (sent dates are replaced, so the omitted rule does not apply) without changing what is echoed or remembered. | [optional] [default to True]
 **show_totals** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to True]
 **include_future_periods** | **bool**| Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **timezone** | **str**|  | [optional] 
 **current_only** | **bool**| Return only current month data (first day of month to today). Boolean (true/false; 1/0 also accepted). | [optional] [default to False]
 **remember** | **bool**| Boolean (true/false; 1/0 also accepted). 1 &#x3D; fill any omitted filter from the caller&#39;s saved set and persist the resulting set when it differs from what is stored. 0 or omitted &#x3D; run on exactly what was sent and leave the saved settings untouched. Any other value is a 400. Note: current_only&#x3D;1 forces the report&#39;s own window and flags, but is never part of what is remembered or echoed. | [optional] [default to False]

### Return type

[**PnlReportResponse**](PnlReportResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | P&amp;L report data (render-ready periods[]) |  -  |
**400** | Invalid parameters |  -  |
**422** | date_from is later than date_to, or project_ids names a label that does not exist in this workspace. project_ids&#x3D;0 (all labels) is valid. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

