from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.async_operation_of_tenants_listing_result import (
    AsyncOperationOfTenantsListingResult,
)
from ...models.azure_authentication_result import AzureAuthenticationResult
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...models.problem_details_404 import ProblemDetails404
from ...models.problem_details_415 import ProblemDetails415
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AzureAuthenticationResult | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v9/accounts/azure/service/listTenantsByToken",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    AsyncOperationOfTenantsListingResult
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | ProblemDetails415
    | None
):
    if response.status_code == 202:
        response_202 = AsyncOperationOfTenantsListingResult.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ProblemDetails400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ProblemDetails401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails404.from_dict(response.json())

        return response_404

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
    AsyncOperationOfTenantsListingResult
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | ProblemDetails415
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
    body: AzureAuthenticationResult | Unset = UNSET,
) -> Response[
    AsyncOperationOfTenantsListingResult
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | ProblemDetails415
]:
    """Get List of Tenants by Token

     The HTTP POST request to the `/accounts/azure/service/listTenantsByToken` endpoint retrieves a list
    of Microsoft Entra tenants to which the Microsoft Azure account used to authenticate to the Azure
    CLI has access.<br> <div class="note"><strong>NOTE</strong> <br>This operation requires
    authentication to the Microsoft Azure Cross-platform Command Line Interface (Azure CLI). That is why
    to complete the operation, you must obtain the value of the `accessTokenCache` parameter.</div>

    Args:
        body (AzureAuthenticationResult | Unset): Specifies information on authentication in
            Microsoft Azure environment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AsyncOperationOfTenantsListingResult | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404 | ProblemDetails415]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AzureAuthenticationResult | Unset = UNSET,
) -> (
    AsyncOperationOfTenantsListingResult
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | ProblemDetails415
    | None
):
    """Get List of Tenants by Token

     The HTTP POST request to the `/accounts/azure/service/listTenantsByToken` endpoint retrieves a list
    of Microsoft Entra tenants to which the Microsoft Azure account used to authenticate to the Azure
    CLI has access.<br> <div class="note"><strong>NOTE</strong> <br>This operation requires
    authentication to the Microsoft Azure Cross-platform Command Line Interface (Azure CLI). That is why
    to complete the operation, you must obtain the value of the `accessTokenCache` parameter.</div>

    Args:
        body (AzureAuthenticationResult | Unset): Specifies information on authentication in
            Microsoft Azure environment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AsyncOperationOfTenantsListingResult | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404 | ProblemDetails415
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AzureAuthenticationResult | Unset = UNSET,
) -> Response[
    AsyncOperationOfTenantsListingResult
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | ProblemDetails415
]:
    """Get List of Tenants by Token

     The HTTP POST request to the `/accounts/azure/service/listTenantsByToken` endpoint retrieves a list
    of Microsoft Entra tenants to which the Microsoft Azure account used to authenticate to the Azure
    CLI has access.<br> <div class="note"><strong>NOTE</strong> <br>This operation requires
    authentication to the Microsoft Azure Cross-platform Command Line Interface (Azure CLI). That is why
    to complete the operation, you must obtain the value of the `accessTokenCache` parameter.</div>

    Args:
        body (AzureAuthenticationResult | Unset): Specifies information on authentication in
            Microsoft Azure environment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AsyncOperationOfTenantsListingResult | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404 | ProblemDetails415]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AzureAuthenticationResult | Unset = UNSET,
) -> (
    AsyncOperationOfTenantsListingResult
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | ProblemDetails404
    | ProblemDetails415
    | None
):
    """Get List of Tenants by Token

     The HTTP POST request to the `/accounts/azure/service/listTenantsByToken` endpoint retrieves a list
    of Microsoft Entra tenants to which the Microsoft Azure account used to authenticate to the Azure
    CLI has access.<br> <div class="note"><strong>NOTE</strong> <br>This operation requires
    authentication to the Microsoft Azure Cross-platform Command Line Interface (Azure CLI). That is why
    to complete the operation, you must obtain the value of the `accessTokenCache` parameter.</div>

    Args:
        body (AzureAuthenticationResult | Unset): Specifies information on authentication in
            Microsoft Azure environment.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AsyncOperationOfTenantsListingResult | ProblemDetails400 | ProblemDetails401 | ProblemDetails403 | ProblemDetails404 | ProblemDetails415
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
