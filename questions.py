labelled = [
    {"question": "What will ensure exchange of position details across frontend and backend for sector-specific software utilization?", "gold": "4.3.2"},
    {"question": "What facilitates the position record capture and extraction?", "gold": "4.3.2"},
    {"question": "Within the domain-specific software tier, which component interacts with the application backend via a standardized connection protocol?", "gold": "6.2"},
    {"question": "What facilitates both one-to-one and one-to-many transmission methods?", "gold": "6.2"},
    {"question": "How do multiple backend hosts coordinate to run the same service across a distributed architecture?", "gold": "6.2"},
    {"question": "Who submits personal credentials to the authentication host to verify access for a specialized application service?", "gold": "7.1"},
    {"question": "What is used to differentiate between end-users within a specialized application and stand for customer identity?", "gold": "7.2"},
    {"question": "In which administrative domains can service-enabling backend hosts be deployed, and how many application backends can they serve?", "gold": "8.2"},
    {"question": "What core platform operation provides positioning capabilities to one or several industry-specific software solutions?", "gold": "9.1"},
    {"question": "Which standardized interface connects the positioning frontend component to its corresponding positioning backend host?", "gold": "9.2.2"},
    {"question": "Which mobile core network function exposes northbound services to a group coordination backend under the Common API Framework?", "gold": "10.2.2"},
    {"question": "Besides communicating with its corresponding backend host, what peer-to-peer interaction does the group handling frontend support?", "gold": "10.2.4.2"},
    {"question": "How does the client-side component responsible for system settings exchange setup parameters with its corresponding backend host?", "gold": "11.2.4.2"},
    {"question": "What role does the central settings backend play in provisioning mobile network parameters across one or more specialized applications?", "gold": "11.2.4.3"},
    {"question": "What specific details must a specialized application backend include when sending a provisioning request to the authentication host?", "gold": "12.3.4.2"},
    {"question": "Under what conditions will an authentication host remove provisioned records upon receiving a deletion request from a specialized application backend?", "gold": "12.3.4.5"},
]

test_style = [
    # --- True / False (4 TRUE, 4 FALSE) ---
    {
        "question": "The SEAL shall enable sharing location data between client and server for vertical applications usage (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "TRUE",
        "gold": "4.3.2",
        "snippet": "enable sharing location data between client and server"
    },
    {
        "question": "The VAL-UU reference point supports unicast delivery mode, while multicast delivery mode is handled over the SEAL-E reference point (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "FALSE",
        "gold": "6.2",
        "snippet": "supports both unicast and multicast delivery modes"
    },
    {
        "question": "A VAL user ID is unique per VAL service provider and can be used to access any SEAL service (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "TRUE",
        "gold": "7.2",
        "snippet": "can be used to access any SEAL service"
    },
    {
        "question": "The configuration management server configures one or more vertical applications with 3GPP system related provisioning information (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "TRUE",
        "gold": "11.2.4.3",
        "snippet": "3GPP system related vertical applications provisioning information"
    },
    {
        "question": "The SEAL server(s) can be deployed either in the PLMN operator domain or in the VAL service provider domain (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "TRUE",
        "gold": "8.2",
        "snippet": "deployed either in the PLMN operator domain"
    },
    {
        "question": "Location management is a VAL application-specific service limited to a single vertical application per deployment (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "FALSE",
        "gold": "9.1",
        "snippet": "related capabilities to one or more vertical applications"
    },
    {
        "question": "The Group management server acts as an API Exposing Function to expose northbound APIs directly to the NEF (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "FALSE",
        "gold": "10.2.2",
        "snippet": "acts as authorized API invoker to consume services"
    },
    {
        "question": "The group management client interacts with the group management server, whereas peer-to-peer interactions between two UEs are handled directly by the VAL server (according to 3GPP Rel-19, TS 23.434 v19.5.0).",
        "options": {},
        "answer": "FALSE",
        "gold": "10.2.4.2",
        "snippet": "corresponding group management client between the two UEs"
    },

    # --- Multiple Choice (Plausible TS 23.434 distractors) ---
    {
        "question": "Over which reference point does a SEAL server interact with another SEAL server for the same SEAL service in distributed deployments? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "VAL-UU",
            "B": "SEAL-E",
            "C": "LM-UU",
            "D": "LM-S"
        },
        "answer": "B",
        "gold": "6.2",
        "snippet": "same SEAL service over SEAL-E reference point"
    },
    {
        "question": "Which function supports the location history store and retrieve capability? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "VAL client",
            "B": "SEAL",
            "C": "GMLC",
            "D": "NEF"
        },
        "answer": "B",
        "gold": "4.3.2",
        "snippet": "support the location history store and retrieve"
    },
    {
        "question": "During a user authentication transaction, to which entity does the VAL user present the user identity? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "VAL server",
            "B": "Configuration management server",
            "C": "Identity management server",
            "D": "Group management client"
        },
        "answer": "C",
        "gold": "7.1",
        "snippet": "user identity to the identity management server"
    },
    {
        "question": "Which items must the VAL server include in a provisioning request message to the identity management server? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "VAL server identity and location history",
            "B": "VAL server identity, security credentials, and service provider specific information",
            "C": "VAL user ID and multicast group keys",
            "D": "Configuration management client ID and PLMN operator domain"
        },
        "answer": "B",
        "gold": "12.3.4.2",
        "snippet": "security credentials of the VAL server, and service provider"
    },
    {
        "question": "Over which reference point does the location management client communicate with the location management server? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "LM-UU reference point",
            "B": "LM-C reference point",
            "C": "LM-S reference point",
            "D": "VAL-UU reference point"
        },
        "answer": "A",
        "gold": "9.2.2",
        "snippet": "management server over the LM-UU reference point"
    },
    {
        "question": "The configuration management client functional entity acts as the application client for what type of transactions? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "Configuration related transactions",
            "B": "User authentication transactions",
            "C": "Location history retrieval transactions",
            "D": "Group management transactions"
        },
        "answer": "A",
        "gold": "11.2.4.2",
        "snippet": "application client for configuration related transactions"
    },
    {
        "question": "To delete provisioning information, to which functional entity does the VAL server send a request message? (according to 3GPP Rel-19, TS 23.434 v19.5.0)",
        "options": {
            "A": "Configuration management server",
            "B": "Identity management server",
            "C": "Group management server",
            "D": "Location management server"
        },
        "answer": "B",
        "gold": "12.3.4.5",
        "snippet": "identity management server to delete the provisioning information"
    }
]
