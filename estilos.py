estilo_main_window = """
    background-color: #2E2E2E; /* Fundo cinza escuro */
"""
estilo_label_menu = """
    color: #FFFFFF; 
    background-color: transparent;
"""
estilo_botao = """
    QPushButton {
        background-color: #D32F2F; /* Fundo vermelho */
        color: #FFFFFF;            /* Texto cinza claro */
        border: 1px solid #606060; /* Borda sutil */
        
        padding: 8px;              /* Espaçamento interno (corrige o "label pequena") */
        border-radius: 8px;        /* Cantos arredondados! */
    }
    
    QPushButton:hover {
        background-color: #F44336; /* Efeito ao passar o mouse */
    }
    
    QPushButton:pressed {
        background-color: #B71C1C; /* Efeito ao clicar */
    }
"""
estilo_dialogo_formulario = """
    QDialog {
        background-color: #2E2E2E; /* Fundo escuro */
    }
    
    /* Define a cor dos rótulos ("NOME:", "ID:") */
    QLabel {
        color: #FFFFFF; /* Texto branco */
        font-size: 14px;
    }
    
    /* Define a cor das caixas de texto */
    QLineEdit {
        background-color: #4A4A4A;  /* Fundo da caixa (cinza médio) */
        color: #E0E0E0;             /* Cor do TEXTO (cinza claro) */
        border: 1px solid #606060;
        border-radius: 4px;
        padding: 5px;
        font-size: 14px;
    }
    
    /* (Opcional) Destaca a caixa quando selecionada */
    QLineEdit:focus {
        border-color: #F44336; /* Usa o vermelho do seu tema */
    }
"""