from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.page_of_availability_set import PageOfAvailabilitySet
from ...models.problem_details_400 import ProblemDetails400
from ...models.problem_details_401 import ProblemDetails401
from ...models.problem_details_403 import ProblemDetails403
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    subscription_id: None | Unset | UUID = UNSET,
    resource_group_name: None | str | Unset = UNSET,
    region: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["Offset"] = offset

    params["Limit"] = limit

    json_subscription_id: None | str | Unset
    if isinstance(subscription_id, Unset):
        json_subscription_id = UNSET
    elif isinstance(subscription_id, UUID):
        json_subscription_id = str(subscription_id)
    else:
        json_subscription_id = subscription_id
    params["SubscriptionId"] = json_subscription_id

    json_resource_group_name: None | str | Unset
    if isinstance(resource_group_name, Unset):
        json_resource_group_name = UNSET
    else:
        json_resource_group_name = resource_group_name
    params["ResourceGroupName"] = json_resource_group_name

    json_region: None | str | Unset
    if isinstance(region, Unset):
        json_region = UNSET
    else:
        json_region = region
    params["Region"] = json_region

    params["ServiceAccountId"] = service_account_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v8/cloudInfrastructure/availabilitySets",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    PageOfAvailabilitySet
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | None
):
    if response.status_code == 200:
        response_200 = PageOfAvailabilitySet.from_dict(response.json())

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
    PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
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
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    subscription_id: None | Unset | UUID = UNSET,
    resource_group_name: None | str | Unset = UNSET,
    region: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
) -> Response[
    PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
]:
    """Get Collection of Availability Sets

     The HTTP GET request to the `/cloudInfrastructure/availabilitySets` endpoint retrieves a list of
    configured availability sets.

    Args:
        offset (int | Unset):
        limit (int | Unset):
        subscription_id (None | Unset | UUID):
        resource_group_name (None | str | Unset):
        region (None | str | Unset):
        service_account_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403]
    """

    kwargs = _get_kwargs(
        offset=offset,
        limit=limit,
        subscription_id=subscription_id,
        resource_group_name=resource_group_name,
        region=region,
        service_account_id=service_account_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    subscription_id: None | Unset | UUID = UNSET,
    resource_group_name: None | str | Unset = UNSET,
    region: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
) -> (
    PageOfAvailabilitySet
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | None
):
    """Get Collection of Availability Sets

     The HTTP GET request to the `/cloudInfrastructure/availabilitySets` endpoint retrieves a list of
    configured availability sets.

    Args:
        offset (int | Unset):
        limit (int | Unset):
        subscription_id (None | Unset | UUID):
        resource_group_name (None | str | Unset):
        region (None | str | Unset):
        service_account_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
    """

    return sync_detailed(
        client=client,
        offset=offset,
        limit=limit,
        subscription_id=subscription_id,
        resource_group_name=resource_group_name,
        region=region,
        service_account_id=service_account_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    subscription_id: None | Unset | UUID = UNSET,
    resource_group_name: None | str | Unset = UNSET,
    region: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
) -> Response[
    PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
]:
    """Get Collection of Availability Sets

     The HTTP GET request to the `/cloudInfrastructure/availabilitySets` endpoint retrieves a list of
    configured availability sets.

    Args:
        offset (int | Unset):
        limit (int | Unset):
        subscription_id (None | Unset | UUID):
        resource_group_name (None | str | Unset):
        region (None | str | Unset):
        service_account_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403]
    """

    kwargs = _get_kwargs(
        offset=offset,
        limit=limit,
        subscription_id=subscription_id,
        resource_group_name=resource_group_name,
        region=region,
        service_account_id=service_account_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    offset: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    subscription_id: None | Unset | UUID = UNSET,
    resource_group_name: None | str | Unset = UNSET,
    region: None | str | Unset = UNSET,
    service_account_id: str | Unset = UNSET,
) -> (
    PageOfAvailabilitySet
    | ProblemDetails400
    | ProblemDetails401
    | ProblemDetails403
    | None
):
    """Get Collection of Availability Sets

     The HTTP GET request to the `/cloudInfrastructure/availabilitySets` endpoint retrieves a list of
    configured availability sets.

    Args:
        offset (int | Unset):
        limit (int | Unset):
        subscription_id (None | Unset | UUID):
        resource_group_name (None | str | Unset):
        region (None | str | Unset):
        service_account_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PageOfAvailabilitySet | ProblemDetails400 | ProblemDetails401 | ProblemDetails403
    """

    return (
        await asyncio_detailed(
            client=client,
            offset=offset,
            limit=limit,
            subscription_id=subscription_id,
            resource_group_name=resource_group_name,
            region=region,
            service_account_id=service_account_id,
        )
    ).parsed
