Encryption
==========

The objects under Settings › Encryption in Stalwart's WebUI.

.. list-table::
   :header-rows: 1

   * - Object
     - What it is
     - Methods
   * - :doc:`Encryption <../objects/encryption>`
     - Configures encryption at rest and the encryption gateway.
     - ``get``, ``set``
   * - :doc:`ExternalPublicKey <../objects/external_public_key>`
     - Public key of a remote recipient used by the encryption gateway, entered manually, kept up to date from a discovery method or learned from received mail.
     - ``get``, ``set``, ``query``
   * - :doc:`SmimeTrustAnchor <../objects/smime_trust_anchor>`
     - Additional certificate authority trusted when validating recipient S/MIME certificates.
     - ``get``, ``set``, ``query``
   * - :doc:`SymmetricKey <../objects/symmetric_key>`
     - Defines a symmetric key used to encrypt blobs at rest. Blobs encrypted with a key cannot be read without it, so keys can only be deleted by the recovery administrator.
     - ``get``, ``set``, ``query``

.. toctree::
   :hidden:

   ../objects/encryption
   ../objects/external_public_key
   ../objects/smime_trust_anchor
   ../objects/symmetric_key
