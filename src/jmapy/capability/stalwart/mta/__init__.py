# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.3.0 schema. Do not edit.

from jmapy.capability.stalwart.mta.mta_connection_strategy import (
    MtaConnectionIpHost,
    MtaConnectionStrategy,
)
from jmapy.capability.stalwart.mta.mta_delivery_schedule import (
    MtaDeliveryExpiration,
    MtaDeliveryExpirationAttempts,
    MtaDeliveryExpirationTtl,
    MtaDeliverySchedule,
    MtaDeliveryScheduleInterval,
    MtaDeliveryScheduleIntervals,
    MtaDeliveryScheduleIntervalsOrDefault,
    MtaDeliveryScheduleIntervalsOrDefaultDefault,
)
from jmapy.capability.stalwart.mta.mta_extensions import MtaExtensions
from jmapy.capability.stalwart.mta.mta_hook import MtaHook
from jmapy.capability.stalwart.mta.mta_inbound_session import MtaInboundSession
from jmapy.capability.stalwart.mta.mta_inbound_throttle import (
    MtaInboundThrottle,
    MtaInboundThrottleKey,
)
from jmapy.capability.stalwart.mta.mta_milter import MilterVersion, MtaMilter
from jmapy.capability.stalwart.mta.mta_outbound_strategy import MtaOutboundStrategy
from jmapy.capability.stalwart.mta.mta_outbound_throttle import (
    MtaOutboundThrottle,
    MtaOutboundThrottleKey,
)
from jmapy.capability.stalwart.mta.mta_queue_quota import (
    MtaQueueQuota,
    MtaQueueQuotaKey,
)
from jmapy.capability.stalwart.mta.mta_route import (
    MtaIpStrategy,
    MtaProtocol,
    MtaRelayAuth,
    MtaRelayAuthBasic,
    MtaRelayAuthClient,
    MtaRelayAuthNone,
    MtaRelayAuthToken,
    MtaRoute,
    MtaRouteCommon,
    MtaRouteMx,
    MtaRouteRelay,
    MtaRouteVariant,
)
from jmapy.capability.stalwart.mta.mta_stage_auth import MtaStageAuth
from jmapy.capability.stalwart.mta.mta_stage_connect import MtaStageConnect
from jmapy.capability.stalwart.mta.mta_stage_data import MtaStageData
from jmapy.capability.stalwart.mta.mta_stage_ehlo import MtaStageEhlo
from jmapy.capability.stalwart.mta.mta_stage_mail import MtaStageMail
from jmapy.capability.stalwart.mta.mta_stage_rcpt import MtaStageRcpt
from jmapy.capability.stalwart.mta.mta_sts import MtaSts, PolicyEnforcement
from jmapy.capability.stalwart.mta.mta_tls_strategy import (
    MtaRequiredOrOptional,
    MtaTlsStrategy,
)
from jmapy.capability.stalwart.mta.mta_virtual_queue import MtaVirtualQueue

__all__ = [
    "MilterVersion",
    "MtaConnectionIpHost",
    "MtaConnectionStrategy",
    "MtaDeliveryExpiration",
    "MtaDeliveryExpirationAttempts",
    "MtaDeliveryExpirationTtl",
    "MtaDeliverySchedule",
    "MtaDeliveryScheduleInterval",
    "MtaDeliveryScheduleIntervals",
    "MtaDeliveryScheduleIntervalsOrDefault",
    "MtaDeliveryScheduleIntervalsOrDefaultDefault",
    "MtaExtensions",
    "MtaHook",
    "MtaInboundSession",
    "MtaInboundThrottle",
    "MtaInboundThrottleKey",
    "MtaIpStrategy",
    "MtaMilter",
    "MtaOutboundStrategy",
    "MtaOutboundThrottle",
    "MtaOutboundThrottleKey",
    "MtaProtocol",
    "MtaQueueQuota",
    "MtaQueueQuotaKey",
    "MtaRelayAuth",
    "MtaRelayAuthBasic",
    "MtaRelayAuthClient",
    "MtaRelayAuthNone",
    "MtaRelayAuthToken",
    "MtaRequiredOrOptional",
    "MtaRoute",
    "MtaRouteCommon",
    "MtaRouteMx",
    "MtaRouteRelay",
    "MtaRouteVariant",
    "MtaStageAuth",
    "MtaStageConnect",
    "MtaStageData",
    "MtaStageEhlo",
    "MtaStageMail",
    "MtaStageRcpt",
    "MtaSts",
    "MtaTlsStrategy",
    "MtaVirtualQueue",
    "PolicyEnforcement",
]
