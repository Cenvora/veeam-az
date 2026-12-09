from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.azure_service_account_export_options import (
    AzureServiceAccountExportOptions,
)
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...models.problem_details_415 import ProblemDetails415
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    body: AzureServiceAccountExportOptions | Unset = UNSET,
    accept: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(accept, Unset):
        headers["Accept"] = accept

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v9/accounts/azure/service/export",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    File
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | None
):
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if response.status_code == 400:
        response_400 = ProblemDetails400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails403.from_dict(response.json())

        return response_403

    if response.status_code == 415:
        response_415 = ProblemDetails415.from_dict(response.json())

        return response_415

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AzureServiceAccountExportOptions | Unset = UNSET,
    accept: None | str | Unset = UNSET,
) -> Response[
    File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415
]:
    """Export Collection of Service Accounts

     The HTTP POST request to the `/accounts/azure/service/export` endpoint exports a list of service
    accounts added to the Veeam Backup for Microsoft Azure configuration database to a .CSV or an .XML
    file.

    Args:
        accept (None | str | Unset): Specifies a media type of representation of the exported
            data. The default value is *text/csv* media type.
        body (AzureServiceAccountExportOptions | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415]
    """

    kwargs = _get_kwargs(
        body=body,
        accept=accept,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AzureServiceAccountExportOptions | Unset = UNSET,
    accept: None | str | Unset = UNSET,
) -> (
    File
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | None
):
    """Export Collection of Service Accounts

     The HTTP POST request to the `/accounts/azure/service/export` endpoint exports a list of service
    accounts added to the Veeam Backup for Microsoft Azure configuration database to a .CSV or an .XML
    file.

    Args:
        accept (None | str | Unset): Specifies a media type of representation of the exported
            data. The default value is *text/csv* media type.
        body (AzureServiceAccountExportOptions | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415
    """

    return sync_detailed(
        client=client,
        body=body,
        accept=accept,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AzureServiceAccountExportOptions | Unset = UNSET,
    accept: None | str | Unset = UNSET,
) -> Response[
    File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415
]:
    """Export Collection of Service Accounts

     The HTTP POST request to the `/accounts/azure/service/export` endpoint exports a list of service
    accounts added to the Veeam Backup for Microsoft Azure configuration database to a .CSV or an .XML
    file.

    Args:
        accept (None | str | Unset): Specifies a media type of representation of the exported
            data. The default value is *text/csv* media type.
        body (AzureServiceAccountExportOptions | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415]
    """

    kwargs = _get_kwargs(
        body=body,
        accept=accept,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AzureServiceAccountExportOptions | Unset = UNSET,
    accept: None | str | Unset = UNSET,
) -> (
    File
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails415
    | None
):
    """Export Collection of Service Accounts

     The HTTP POST request to the `/accounts/azure/service/export` endpoint exports a list of service
    accounts added to the Veeam Backup for Microsoft Azure configuration database to a .CSV or an .XML
    file.

    Args:
        accept (None | str | Unset): Specifies a media type of representation of the exported
            data. The default value is *text/csv* media type.
        body (AzureServiceAccountExportOptions | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails415
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            accept=accept,
        )
    ).parsed
