-- public.dim_client définition

-- Drop table

-- DROP TABLE public.dim_client;

CREATE TABLE public.dim_client (
	client_key serial4 NOT NULL,
	age int4 NOT NULL,
	sexe varchar NOT NULL,
	nb_enfants int4 NOT NULL,
	CONSTRAINT dim_client_pkey PRIMARY KEY (client_key)
);
-- public.dim_sante définition

-- Drop table

-- DROP TABLE public.dim_sante;

CREATE TABLE public.dim_sante (
	sante_key serial4 NOT NULL,
	bmi float8 NOT NULL,
	fumeur bool NOT NULL,
	CONSTRAINT dim_sante_pkey PRIMARY KEY (sante_key)
);
-- public.dim_region définition

-- Drop table

-- DROP TABLE public.dim_region;

CREATE TABLE public.dim_region (
	region_key serial4 NOT NULL,
	nom_region varchar NOT NULL,
	CONSTRAINT dim_region_pkey PRIMARY KEY (region_key)
);
-- public.fact_frais_medicaux définition

-- Drop table

-- DROP TABLE public.fact_frais_medicaux;

CREATE TABLE public.fact_frais_medicaux (
	id_contrat serial4 NOT NULL,
	client_key int4 NOT NULL,
	sante_key int4 NOT NULL,
	region_key int4 NOT NULL,
	charges float8 NOT NULL,
	CONSTRAINT fact_frais_medicaux_pkey PRIMARY KEY (id_contrat)
);


-- public.fact_frais_medicaux clés étrangères

ALTER TABLE public.fact_frais_medicaux ADD CONSTRAINT fact_frais_medicaux_client_key_fkey FOREIGN KEY (client_key) REFERENCES public.dim_client(client_key);
ALTER TABLE public.fact_frais_medicaux ADD CONSTRAINT fact_frais_medicaux_region_key_fkey FOREIGN KEY (region_key) REFERENCES public.dim_region(region_key);
ALTER TABLE public.fact_frais_medicaux ADD CONSTRAINT fact_frais_medicaux_sante_key_fkey FOREIGN KEY (sante_key) REFERENCES public.dim_sante(sante_key);