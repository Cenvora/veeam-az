from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_of_network_security_group import PageOfNetworkSecurityGroup
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    region_id: None | str | Unset = UNSET,
    subscription_id: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_region_id: None | str | Unset
    if isinstance(region_id, Unset):
        json_region_id = UNSET
    else:
        json_region_id = region_id
    params["RegionId"] = json_region_id

    json_subscription_id: None | str | Unset
    if isinstance(subscription_id, Unset):
        json_subscription_id = UNSET
    else:
        json_subscription_id = subscription_id
    params["SubscriptionId"] = json_subscription_id

    params["ServiceAccountId"] = service_account_id

    params["Offset"] = offset

    params["Limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v8/cloudInfrastructure/networkSecurityGroups",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    PageOfNetworkSecurityGroup
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | None
):
    if response.status_code == 200:
        response_200 = PageOfNetworkSecurityGroup.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    PageOfNetworkSecurityGroup
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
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
    region_id: None | str | Unset = UNSET,
    subscription_id: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[
    PageOfNetworkSecurityGroup
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
]:
    """Get Collection of Network Security Groups

     The HTTP GET request to the `/cloudInfrastructure/networkSecurityGroups` endpoint retrieves a list
    all network security groups available for Veeam Backup for Microsoft Azure.

    Args:
        region_id (None | str | Unset):
        subscription_id (None | str | Unset):
        service_account_id (str | Unset):
        offset (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageOfNetworkSecurityGroup | ProblemDetails400 | ProblemDetails401 | ProblemDetails403]
    """

    kwargs = _get_kwargs(
        region_id=region_id,
        subscription_id=subscription_id,
        service_account_id=service_account_id,
        offset=offset,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    region_id: None | str | Unset = UNSET,
    subscription_id: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> (
    PageOfNetworkSecurityGroup
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | None
):
    """Get Collection of Network Security Groups

     The HTTP GET request to the `/cloudInfrastructure/networkSecurityGroups` endpoint retrieves a list
    all network security groups available for Veeam Backup for Microsoft Azure.

    Args:
        region_id (None | str | Unset):
        subscription_id (None | str | Unset):
        service_account_id (str | Unset):
        offset (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageOfNetworkSecurityGroup | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
    """

    return sync_detailed(
        client=client,
        region_id=region_id,
        subscription_id=subscription_id,
        service_account_id=service_account_id,
        offset=offset,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    region_id: None | str | Unset = UNSET,
    subscription_id: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[
    PageOfNetworkSecurityGroup
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
]:
    """Get Collection of Network Security Groups

     The HTTP GET request to the `/cloudInfrastructure/networkSecurityGroups` endpoint retrieves a list
    all network security groups available for Veeam Backup for Microsoft Azure.

    Args:
        region_id (None | str | Unset):
        subscription_id (None | str | Unset):
        service_account_id (str | Unset):
        offset (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageOfNetworkSecurityGroup | ProblemDetails400 | ProblemDetails401 | ProblemDetails403]
    """

    kwargs = _get_kwargs(
        region_id=region_id,
        subscription_id=subscription_id,
        service_account_id=service_account_id,
        offset=offset,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    region_id: None | str | Unset = UNSET,
    subscription_id: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> (
    PageOfNetworkSecurityGroup
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | None
):
    """Get Collection of Network Security Groups

     The HTTP GET request to the `/cloudInfrastructure/networkSecurityGroups` endpoint retrieves a list
    all network security groups available for Veeam Backup for Microsoft Azure.

    Args:
        region_id (None | str | Unset):
        subscription_id (None | str | Unset):
        service_account_id (str | Unset):
        offset (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageOfNetworkSecurityGroup | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
    """

    return (
        await asyncio_detailed(
            client=client,
            region_id=region_id,
            subscription_id=subscription_id,
            service_account_id=service_account_id,
            offset=offset,
            limit=limit,
        )
    ).parsed
