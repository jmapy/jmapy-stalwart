# Copyright (c) 2026 Nathan Zilora
# SPDX-License-Identifier: MIT
#
# Generated from the Stalwart v1.0.3 schema. Do not edit.

from enum import StrEnum
from typing import Annotated, ClassVar, Literal, Self

from jmapy.models import ID
from jmapy.orm import DataType, GettableData, NullReference, Reference, SettableData
from pydantic import Tag

from jmapy.capability.stalwart._variants import BY_TYPE


class ModelSize(StrEnum):
    V16 = "16"
    """65k."""
    V17 = "17"
    """131k."""
    V18 = "18"
    """262k."""
    V19 = "19"
    """524k."""
    V20 = "20"
    """1M."""
    V21 = "21"
    """2M."""
    V22 = "22"
    """4M."""
    V23 = "23"
    """8M."""
    V24 = "24"
    """16M."""
    V25 = "25"
    """33M."""
    V26 = "26"
    """67M."""
    V27 = "27"
    """134M."""
    V28 = "28"
    """268M."""


type SpamClassifierModel = Annotated[
    Annotated[SpamClassifierFtrlFh, Tag("FtrlFh")]
    | Annotated[SpamClassifierFtrlCcfh, Tag("FtrlCcfh")]
    | Annotated[SpamClassifierModelDisabled, Tag("Disabled")],
    BY_TYPE,
]


class SpamClassifierModelDisabled(DataType):
    """Disabled."""

    data_type: Reference[Self, Literal["Disabled"]] = Reference(
        Literal["Disabled"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""


class FtrlParameters(DataType):
    alpha: Reference[Self, float] = Reference(float, default=2.0)
    """The alpha parameter for the FTRL-Proximal algorithm."""
    beta: Reference[Self, float] = Reference(float, default=1.0)
    """The beta parameter for the FTRL-Proximal algorithm."""
    num_features: Reference[Self, ModelSize | str] = Reference(
        ModelSize | str, default=ModelSize.V20
    )
    """The number of parameters (2^n)."""
    l_1_ratio: Reference[Self, float] = Reference(float, default=0.001)
    """The L1 regularization parameter for the FTRL-Proximal algorithm."""
    l_2_ratio: Reference[Self, float] = Reference(float, default=0.0001)
    """The L2 regularization parameter for the FTRL-Proximal algorithm."""


class SpamClassifierFtrlFh(DataType):
    """FTRL-Proximal + Feature Hashing."""

    data_type: Reference[Self, Literal["FtrlFh"]] = Reference(
        Literal["FtrlFh"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    parameters: Reference[Self, FtrlParameters] = Reference(FtrlParameters, default=...)
    """Hyperparameters for the FTRL-FH model."""
    feature_l2_normalize: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to L2-normalize feature values in the spam classifier."""
    feature_log_scale: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to apply sublinear scaling to feature values in the spam classifier."""


class SpamClassifierFtrlCcfh(DataType):
    """FTRL-Proximal + Cuckoo Feature Hashing."""

    data_type: Reference[Self, Literal["FtrlCcfh"]] = Reference(
        Literal["FtrlCcfh"], attr_name="@type", init=False
    )
    """The variant this is, its `@type`."""
    indicator_parameters: Reference[Self, FtrlParameters] = Reference(
        FtrlParameters, default=...
    )
    """Hyperparameters for the indicator features in the FTRL-CCFH model."""
    parameters: Reference[Self, FtrlParameters] = Reference(FtrlParameters, default=...)
    """Hyperparameters for the FTRL-FH model."""
    feature_l2_normalize: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to L2-normalize feature values in the spam classifier."""
    feature_log_scale: Reference[Self, bool] = Reference(bool, default=True)
    """Whether to apply sublinear scaling to feature values in the spam classifier."""


class SpamClassifier(GettableData, SettableData, DataType):  # pyright: ignore[reportUnsafeMultipleInheritance]
    """
    The `x:SpamClassifier` object.

    Configures the spam classifier model, training parameters, and auto-learning
    settings.
    """

    __data_type_name__: ClassVar[str] = "x:SpamClassifier"

    id: Reference[Self, ID] = Reference(ID, init=False)
    """The id the server gave the object."""
    model: Reference[Self, SpamClassifierModel] = Reference(
        SpamClassifierModel, default=...
    )
    """The spam classifier model to use."""
    min_ham_samples: Reference[Self, int] = Reference(int, default=100)
    """Minimum number of ham samples required for training."""
    min_spam_samples: Reference[Self, int] = Reference(int, default=100)
    """Minimum number of spam samples required for training."""
    train_interval: NullReference[Self, int] = NullReference(int, default=43200000)
    """
    How often to train the spam classifier.

    In milliseconds.
    """
    hold_samples_for: Reference[Self, int] = Reference(int, default=15552000000)
    """
    Duration to hold training samples for.

    In milliseconds.
    """
    reservoir_capacity: Reference[Self, int] = Reference(int, default=1024)
    """The capacity of the training sample reservoir."""
    learn_spam_from_rbl_hits: Reference[Self, int] = Reference(int, default=2)
    """
    Minimum number of distinct DNSBL tags (named with the `RBL_` prefix and scoring
    above 1.0) that a message classified as spam must receive to be auto-learned as
    spam. Set to 0 to disable.
    """
    learn_spam_from_traps: Reference[Self, bool] = Reference(bool, default=True)
    """Train as spam messages sent to spam trap addresses."""
    learn_ham_from_card: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to automatically learn ham messages from senders in the user's address book.
    """
    learn_ham_from_reply: Reference[Self, bool] = Reference(bool, default=True)
    """
    Whether to automatically learn ham messages that are replies to messages sent by the
    recipient.
    """
