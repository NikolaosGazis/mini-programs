// Header Files //
#include <stdio.h>
#include <stdlib.h>
#include <time.h>


// Constants //
#define CLEAR_BUFFER do { int ch; while ((ch = getchar()) != '\n' && ch != EOF); } while (0)
#define BOARD_SIZE 15
#define CHAIN 5
#define EMPTY '+'
#define PLAYER 'X'
#define COMPUTER 'O'
#define DIRECTIONS 4


// Function Declaration //
void init_board(char board[BOARD_SIZE][BOARD_SIZE], int size);
void print_board(char board[BOARD_SIZE][BOARD_SIZE], int size);
void print_stats(int player_wins, int draws, int computer_wins);
void update_stats(int result, int *player_wins, int *draws, int *computer_wins);
void print_result(int result);
int next_turn(int turn);
int winner(char board[BOARD_SIZE][BOARD_SIZE], int size, int turn, int *result);
void player(char board[BOARD_SIZE][BOARD_SIZE], int size, int *row, int *col);
void computer(char board[BOARD_SIZE][BOARD_SIZE], int size, int *row, int *col);
int play_again();


// Core //
int main(void) {
    int play, size, turn, row, col, result;
    int player_wins, draws, computer_wins;
    char board[BOARD_SIZE][BOARD_SIZE];

    // Variables //
    size = BOARD_SIZE;
    play = 1;
    player_wins = 0;
    draws = 0;
    computer_wins = 0;

    srand((unsigned int)time(NULL)); // Without this the computer repeats the same game.

    while(play) {
        printf("--- G O M O K U --- \n");
        init_board(board, size);
        print_stats(player_wins, draws, computer_wins);
        print_board(board, size);

        turn = 1;
        result = 0;
        while(result == 0) {
            if (next_turn(turn) == 1) {
                player(board, size, &row, &col);
                board[row][col] = PLAYER;
            }
            if (next_turn(turn) == 0) {
                computer(board, size, &row, &col);
                board[row][col] = COMPUTER;
            }
            print_stats(player_wins, draws, computer_wins);
            print_board(board, size);

            // Checked after the move, for the side that just played //
            winner(board, size, turn, &result);
            turn++;
        }
        update_stats(result, &player_wins, &draws, &computer_wins);
        print_result(result);
        play = play_again();
    }
    return 0;
}


// Functions/Methods //
void init_board(char board[BOARD_SIZE][BOARD_SIZE], int size) {
    int i, j;
    for(i=0; i<size; i++) {
        for(j=0; j<size; j++) {
            board[i][j] = EMPTY;
        }
    }
}


void print_board(char board[BOARD_SIZE][BOARD_SIZE], int size) {
    int i, j;

    // Column numbers, so the coordinates are not guessed blind. The 7 space gutter lines
    // each number up with its own cell, which sits at 7 + 4*j on the rows below //
    printf("       ");
    for(j=0; j<size; j++) { printf("%-4d", j+1); }
    printf("\n");

    printf("   ");
    for(j=0; j<(4*size)+5; j++) { printf("-"); }
    printf("\n");

    for(i=0; i<size; i++) {
        printf("   |");
        for(j=0; j<=size; j++) { printf("   |"); }
        printf("\n");

        printf("%-3d|---", i+1);
        for(j=0; j<size; j++) { printf("%c---", board[i][j]); }
        printf("|\n");
    }

    printf("   |");
    for(j=0; j<=size; j++) { printf("   |"); }
    printf("\n");

    printf("   ");
    for(j=0; j<(4*size)+5; j++) { printf("-"); }
    printf("\n");
}


void print_stats(int player_wins, int draws, int computer_wins) {
    printf("Current Sessions results!\n");
    printf("-------------------------\n");

    printf("Your wins: %d\n", player_wins);
    printf("Draws: %d\n", draws);
    printf("Computer Wins: %d\n", computer_wins);

    printf("-------------------------\n");
}


void update_stats(int result, int *player_wins, int *draws, int *computer_wins) {
    if (result == 1) { *player_wins += 1; }
    else if (result == 2) { *computer_wins += 1; }
    else if (result == -1) { *draws += 1; }
}


void print_result(int result) {
    if (result == 1) { printf("[SYSTEM] Congratulations! You win!\n"); }
    else if (result == 2) { printf("[SYSTEM] Computer takes this one.\n"); }
    else if (result == -1) { printf("[SYSTEM] No winner. Its a draw!\n"); }
}


int next_turn(int turn) {
    turn = turn % 2;
    return turn;
}


int winner(char board[BOARD_SIZE][BOARD_SIZE], int size, int turn, int *result) {
    int i, j, k, d, r, c, found, spaces;
    char mark;

    // One scanner for all four directions - right, down, down-right, down-left //
    int dir_row[DIRECTIONS] = {0, 1, 1,  1};
    int dir_col[DIRECTIONS] = {1, 0, 1, -1};

    found = 0;
    spaces = 0;
    mark = ((turn % 2) == 1) ? PLAYER : COMPUTER;

    for (i=0; i<size; i++) {
        for (j=0; j<size; j++) {
            if (board[i][j] == EMPTY) { spaces += 1; }
        }
    }

    for (i=0; i<size && found==0; i++) {
        for (j=0; j<size && found==0; j++) {
            if (board[i][j] != mark) { continue; }

            for (d=0; d<DIRECTIONS; d++) {
                // Check the far end first, so the chain never runs off the board //
                r = i + dir_row[d] * (CHAIN - 1);
                c = j + dir_col[d] * (CHAIN - 1);
                if (r<0 || r>=size || c<0 || c>=size) { continue; }

                for (k=0; k<CHAIN; k++) {
                    if (board[i + dir_row[d]*k][j + dir_col[d]*k] != mark) { break; }
                }
                if (k == CHAIN) { found = 1; }
            }
        }
    }

    if (found == 1) {
        if ((turn % 2) == 1) { *result = 1; }
        else { *result = 2; }
    }
    else if (spaces == 0) { *result = -1; }
    else { *result = 0; }

    return *result;
}


void player(char board[BOARD_SIZE][BOARD_SIZE], int size, int *row, int *col) {
    int fun_row, fun_col, read;

    do {
        do {
            printf("[SYSTEM] Give the Row you want to enter the X: ");
            read = scanf("%d", &fun_row);

            if (read == EOF) { exit(0); } // Input closed, nothing left to play with.
            if (read != 1) { CLEAR_BUFFER; fun_row = 0; } // Not a number, ask again.

        } while (fun_row<1 || fun_row>size);

        do {
            printf("[SYSTEM] Give the Column you want to enter the X: ");
            read = scanf("%d", &fun_col);

            if (read == EOF) { exit(0); }
            if (read != 1) { CLEAR_BUFFER; fun_col = 0; }

        } while (fun_col<1 || fun_col>size);

        if (board[fun_row-1][fun_col-1] != EMPTY) {
            printf("[SYSTEM] That spot is taken, pick another.\n");
        }

    } while (board[fun_row-1][fun_col-1] != EMPTY);

    *row = fun_row - 1;
    *col = fun_col - 1;
}


void computer(char board[BOARD_SIZE][BOARD_SIZE], int size, int *row, int *col) {
    int fun_row, fun_col;

    do {
        fun_row = rand() % size; // Already 0 based, so no offset is taken off it.
        fun_col = rand() % size;

    } while (board[fun_row][fun_col] != EMPTY);

    *row = fun_row;
    *col = fun_col;
}


int play_again() {
    char question;
    int read, play;

    printf("[SYSTEM] You want to play again? (y/n)\n-->");
    read = scanf(" %c", &question);

    if (read != 1) { play = 0; }
    else if (question == 'y' || question == 'Y') { play = 1; }
    else { play = 0; }

    return play;
}


/*
~ Notes ~
• Compile -> gcc -Wall -Wextra -std=c99 -o gomoku.exe gomoku.c
• gomoku.exe is gitignored, so rebuild it after changing this file.
*/
